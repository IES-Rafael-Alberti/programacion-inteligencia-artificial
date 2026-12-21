import contextlib
import csv
import io
from pathlib import Path
import sys
import tempfile
import threading
import unittest
from unittest import mock
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import movielens_split as split


class MovieLensSplitTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="movie lens ")
        self.root = Path(self.tmp.name)
        self.output = self.root / "output data"
        self.archive = self.root / "input data.zip"

    def tearDown(self):
        self.tmp.cleanup()

    def make_zip(self, content, name="ml-32m/ratings.csv"):
        with zipfile.ZipFile(self.archive, "w") as archive:
            archive.writestr(name, content)

    def run_main(self, args):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = split.main(args)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_boundaries_no_exclusions_and_repeatable(self):
        header = "userId,movieId,rating,timestamp,extra\n"
        times = [1672531201, 1640995199, 1640995200, 1640995201,
                 1672531199, 1672531200, 1640995198]
        self.make_zip(header + "".join("{},2,3,{},x\n".format(i, t)
                                       for i, t in enumerate(times)))
        split.prepare(self.archive, self.output)
        second = self.root / "second"
        split.prepare(self.archive, second)
        expected = {"train": {"1", "6"}, "val": {"2", "3", "4"},
                    "test": {"0", "5"}}
        seen = []
        for name, ids in expected.items():
            path = self.output / (name + ".csv")
            self.assertEqual(path.read_bytes(), (second / path.name).read_bytes())
            with path.open(newline="") as stream:
                reader = csv.DictReader(stream)
                self.assertEqual(reader.fieldnames, header.strip().split(","))
                rows = list(reader)
            self.assertEqual({row["userId"] for row in rows}, ids)
            seen.extend(row["userId"] for row in rows)
        self.assertEqual(len(seen), len(set(seen)))
        self.assertEqual(len(seen), len(times))

    def test_errors_retain_incomplete_output(self):
        cases = [
            ("userId,movieId,rating,timestamp\n1,2,3,invalid\n", "timestamp"),
            ("userId,movieId,rating\n1,2,3\n", "header"),
            ("userId,movieId,rating,timestamp\n1,2,3\n", "column"),
        ]
        for index, (content, message) in enumerate(cases):
            with self.subTest(message=message):
                self.make_zip(content)
                output = self.root / ("bad-" + str(index))
                code, _, error = self.run_main(["prepare", str(self.archive), str(output)])
                self.assertEqual(code, 1)
                self.assertIn(message, error)
                self.assertIn(str(output), error)
                self.assertTrue(output.is_dir())
                self.assertFalse((output / split.COMPLETE).exists())
        for index, data in enumerate((b"not a zip", None)):
            if data is None:
                self.archive.unlink()
            else:
                self.archive.write_bytes(data)
            output = self.root / ("bad-zip-" + str(index))
            code, _, error = self.run_main(["prepare", str(self.archive), str(output)])
            self.assertEqual(code, 1)
            self.assertIn("Error:", error)
            self.assertTrue(output.is_dir())
            self.assertIn(str(output), error)
            self.assertFalse((output / split.COMPLETE).exists())

    def test_missing_ratings_and_no_overwrite(self):
        self.make_zip("anything", "other.csv")
        code, _, error = self.run_main(["prepare", str(self.archive), str(self.output)])
        self.assertEqual(code, 1)
        self.assertIn("ratings.csv", error)
        marker = self.output / "keep"
        marker.write_text("unchanged")
        code, _, error = self.run_main(["prepare", str(self.archive), str(self.output)])
        self.assertEqual(code, 1)
        self.assertIn("already exists", error)
        self.assertEqual(marker.read_text(), "unchanged")

    def test_development_never_opens_test_and_final_is_explicit(self):
        self.make_zip("userId,movieId,rating,timestamp\n1,2,3,1672531200\n")
        split.prepare(self.archive, self.output)
        original_open = Path.open
        opened = []

        def tracked_open(path, *args, **kwargs):
            opened.append(path.name)
            return original_open(path, *args, **kwargs)

        with mock.patch.object(Path, "open", tracked_open):
            code, out, err = self.run_main(["paths", str(self.output)])
            self.assertEqual(code, 0)
            self.assertEqual(err, "")
            self.assertNotIn("test", out)
            self.assertEqual(opened, [])
            self.assertEqual(split.development_paths(self.output),
                             (self.output / "train.csv", self.output / "val.csv"))
            code, out, err = self.run_main(["paths", str(self.output), "--final"])
            self.assertEqual(code, 0)
            self.assertIn("WARNING", err)
            self.assertIn("test.csv", out)
            self.assertEqual(opened, ["test.csv"])

    def test_concurrent_reservation_and_incomplete_paths(self):
        self.make_zip("userId,movieId,rating,timestamp\n1,2,3,1\n")
        entered, release = threading.Event(), threading.Event()
        original_zip = split.zipfile.ZipFile
        failures = []

        def delayed_zip(*args, **kwargs):
            entered.set()
            if not release.wait(5):
                raise RuntimeError("Timed out waiting for concurrent test")
            return original_zip(*args, **kwargs)

        def worker():
            try:
                split.prepare(self.archive, self.output)
            except BaseException as exc:
                failures.append(exc)

        with mock.patch.object(split.zipfile, "ZipFile", side_effect=delayed_zip):
            thread = threading.Thread(target=worker)
            thread.start()
            try:
                self.assertTrue(entered.wait(5))
                with self.assertRaises(FileExistsError):
                    split.prepare(self.archive, self.output)
                for args in (["paths", str(self.output)],
                             ["paths", str(self.output), "--final"]):
                    code, out, err = self.run_main(args)
                    self.assertEqual(code, 1)
                    self.assertEqual(out, "")
                    self.assertIn("incomplete", err)
            finally:
                release.set()
                thread.join(5)
        self.assertFalse(thread.is_alive())
        self.assertEqual(failures, [])
        self.assertTrue((self.output / split.COMPLETE).is_dir())
        self.assertEqual(self.run_main(["paths", str(self.output)])[0], 0)

    def test_error_preserves_foreign_files(self):
        self.make_zip("userId,movieId,rating,timestamp\n1,2,3,bad\n")
        original_reader = split.csv.reader

        def reader_with_foreign_file(*args, **kwargs):
            reader = original_reader(*args, **kwargs)

            class Reader:
                @property
                def line_num(self):
                    return reader.line_num

                def __iter__(self):
                    return self

                def __next__(self):
                    row = next(reader)
                    if reader.line_num == 2:
                        (self_output / "foreign").write_text("keep")
                    return row

            return Reader()

        self_output = self.output
        with mock.patch.object(split.csv, "reader", side_effect=reader_with_foreign_file):
            with self.assertRaises(ValueError):
                split.prepare(self.archive, self.output)
        self.assertEqual((self.output / "foreign").read_text(), "keep")
        self.assertEqual(sorted(p.name for p in self.output.iterdir()),
                         ["foreign", "test.csv", "train.csv", "val.csv"])

    def test_missing_partition_and_test_not_inspected_during_development(self):
        self.make_zip("userId,movieId,rating,timestamp\n1,2,3,1\n")
        split.prepare(self.archive, self.output)
        test = self.output / "test.csv"
        test.unlink()
        self.assertEqual(self.run_main(["paths", str(self.output)])[0], 0)
        code, _, error = self.run_main(["paths", str(self.output), "--final"])
        self.assertEqual(code, 1)
        self.assertIn("test.csv", error)
        for name in ("train.csv", "val.csv"):
            path = self.output / name
            path.unlink()
            code, _, error = self.run_main(["paths", str(self.output)])
            self.assertEqual(code, 1)
            self.assertIn(name, error)
            path.touch()

    def test_header_only_rejected_and_empty_partitions_allowed(self):
        header = "userId,movieId,rating,timestamp\n"
        self.make_zip(header)
        code, _, error = self.run_main(["prepare", str(self.archive), str(self.output)])
        self.assertEqual(code, 1)
        self.assertIn("no data rows", error)
        self.assertFalse((self.output / split.COMPLETE).exists())
        self.make_zip(header + "1,2,3,1\n")
        code, _, error = self.run_main(["prepare", str(self.archive), str(self.root / "valid")])
        self.assertEqual(code, 0)
        self.assertEqual(error, "")

    def test_multiple_ratings_rejected(self):
        with zipfile.ZipFile(self.archive, "w") as archive:
            archive.writestr("a/ratings.csv", "first")
            archive.writestr("b/ratings.csv", "second")
        code, _, error = self.run_main(["prepare", str(self.archive), str(self.output)])
        self.assertEqual(code, 1)
        self.assertIn("exactly one", error)
        self.assertTrue(self.output.is_dir())
        self.assertFalse((self.output / split.COMPLETE).exists())

    def test_write_failure_preserves_modified_output(self):
        self.make_zip("userId,movieId,rating,timestamp\n1,2,3,1\n")
        original_mkdir = Path.mkdir

        def fail_marker(path, *args, **kwargs):
            if path.name == split.COMPLETE:
                (self.output / "train.csv").write_text("modified by another process")
                raise OSError("simulated write failure")
            return original_mkdir(path, *args, **kwargs)

        with mock.patch.object(Path, "mkdir", fail_marker):
            code, _, error = self.run_main(["prepare", str(self.archive), str(self.output)])
        self.assertEqual(code, 1)
        self.assertIn("simulated write failure", error)
        self.assertIn(str(self.output), error)
        self.assertEqual((self.output / "train.csv").read_text(),
                         "modified by another process")
        self.assertFalse((self.output / split.COMPLETE).exists())

    def test_data_file_creation_failure_retains_partial_files(self):
        self.make_zip("userId,movieId,rating,timestamp\n1,2,3,1\n")
        original_open = Path.open

        def fail_on_val(path, *args, **kwargs):
            if path.name == "val.csv" and args and args[0] == "x":
                raise OSError("simulated file write failure")
            return original_open(path, *args, **kwargs)

        with mock.patch.object(Path, "open", fail_on_val):
            code, _, error = self.run_main(["prepare", str(self.archive), str(self.output)])
        self.assertEqual(code, 1)
        self.assertIn("simulated file write failure", error)
        self.assertTrue((self.output / "train.csv").is_file())
        self.assertFalse((self.output / split.COMPLETE).exists())

    def test_existing_symlink_is_not_replaced(self):
        target = self.root / "target"
        target.mkdir()
        try:
            self.output.symlink_to(target, target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("Directory symlinks are unavailable")
        with self.assertRaises(FileExistsError):
            split.prepare(self.archive, self.output)
        self.assertTrue(self.output.is_symlink())
        self.assertEqual(list(target.iterdir()), [])

    def test_cleanup_does_not_follow_replaced_directory_symlink(self):
        target = self.root / "target"
        target.mkdir()
        (target / "foreign").write_text("keep")
        probe = self.root / "probe"
        try:
            probe.symlink_to(target, target_is_directory=True)
            probe.unlink()
        except (OSError, NotImplementedError):
            self.skipTest("Directory symlinks are unavailable")

        def replace_then_fail(*args, **kwargs):
            self.output.rmdir()
            self.output.symlink_to(target, target_is_directory=True)
            raise ValueError("simulated failure")

        with mock.patch.object(split.zipfile, "ZipFile", side_effect=replace_then_fail):
            with self.assertRaises(ValueError):
                split.prepare(self.archive, self.output)
        self.assertTrue(self.output.is_symlink())
        self.assertEqual((target / "foreign").read_text(), "keep")


if __name__ == "__main__":
    unittest.main()
