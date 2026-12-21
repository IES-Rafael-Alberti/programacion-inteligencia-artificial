"""Prepare chronological MovieLens ratings without loading them into memory.

The output directory is reserved for cooperating processes. Incomplete output
is retained for manual inspection and removal. Empty partitions are permitted
without warnings or counts; a ratings file with no data rows is rejected.
The marker is a workflow convention, not a restriction on data access.
"""

import argparse
import csv
import io
from pathlib import Path
import sys
import zipfile
import zlib

TRAIN_END = 1640995200
VAL_END = 1672531200
COMPLETE = ".complete"


def prepare(zip_path, output_dir):
    """Split ratings.csv into a new directory for cooperating processes."""
    output = Path(output_dir)
    try:
        output.mkdir()
    except FileExistsError:
        raise FileExistsError("Output already exists: {}".format(output))
    try:
        with zipfile.ZipFile(zip_path) as archive:
            matches = [item for item in archive.infolist()
                       if not item.is_dir() and item.filename.split("/")[-1] == "ratings.csv"]
            if len(matches) != 1:
                raise ValueError("ZIP must contain exactly one ratings.csv")
            with archive.open(matches[0]) as raw:
                with io.TextIOWrapper(raw, encoding="utf-8-sig", newline="") as text:
                    reader = csv.reader(text, strict=True)
                    header = next(reader, None)
                    required = {"userId", "movieId", "rating", "timestamp"}
                    if not header or len(set(header)) != len(header) or not required.issubset(header):
                        raise ValueError("Invalid ratings.csv header: expected userId, movieId, rating and timestamp")
                    timestamp_index = header.index("timestamp")
                    has_rows = False
                    from contextlib import ExitStack
                    with ExitStack() as stack:
                        writers = {}
                        for name in ("train", "val", "test"):
                            path = output / (name + ".csv")
                            stream = stack.enter_context(path.open(
                                "x", encoding="utf-8", newline=""))
                            writers[name] = csv.writer(stream, lineterminator="\n")
                            writers[name].writerow(header)
                        for row in reader:
                            has_rows = True
                            if len(row) != len(header):
                                raise ValueError("Invalid column count at CSV line {}".format(reader.line_num))
                            try:
                                timestamp = int(row[timestamp_index])
                            except ValueError:
                                raise ValueError("Invalid timestamp at CSV line {}: {!r}".format(
                                    reader.line_num, row[timestamp_index]))
                            name = "train" if timestamp < TRAIN_END else "val" if timestamp < VAL_END else "test"
                            writers[name].writerow(row)
                        if not has_rows:
                            raise ValueError("ratings.csv has no data rows")
        # All data files are closed before the marker becomes visible.
        (output / COMPLETE).mkdir()
    except BaseException:
        print("Incomplete output retained for manual review and removal: {}".format(output),
              file=sys.stderr)
        raise


def _require_complete(output_dir):
    directory = Path(output_dir)
    if not (directory / COMPLETE).is_dir():
        raise ValueError("Output is incomplete or missing: {}".format(directory))
    return directory


def _require_files(directory, names):
    for name in names:
        if not (directory / name).is_file():
            raise ValueError("Required output file is missing: {}".format(directory / name))


def development_paths(output_dir):
    """Check and return train and validation paths without accessing test."""
    directory = _require_complete(output_dir)
    _require_files(directory, ("train.csv", "val.csv"))
    return directory / "train.csv", directory / "val.csv"


def final_test_path(output_dir):
    """Return the test path after an explicit final-stage warning."""
    print("WARNING: Final test access. Do not use test to select or tune a model.",
          file=sys.stderr)
    directory = _require_complete(output_dir)
    _require_files(directory, ("test.csv",))
    return directory / "test.csv"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command")
    split = commands.add_parser("prepare", help="split a MovieLens ZIP into a new directory")
    split.add_argument("zip_path")
    split.add_argument("output_dir")
    paths = commands.add_parser("paths", help="show development paths, or access test explicitly")
    paths.add_argument("output_dir")
    paths.add_argument("--final", action="store_true", help="open test for the final stage")
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 2
    try:
        if args.command == "prepare":
            prepare(args.zip_path, args.output_dir)
            print("Prepared chronological splits.")
        elif args.final:
            path = final_test_path(args.output_dir)
            with path.open("r", encoding="utf-8", newline=""):
                print(path)
        else:
            for path in development_paths(args.output_dir):
                print(path)
    except (OSError, ValueError, UnicodeError, csv.Error, zipfile.BadZipFile,
            EOFError, RuntimeError, zlib.error) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
