"""Piloto PIA: inspección/publicación de recursos mediante el flujo web de DWES.

Credenciales y cookies solo en memoria. No imprime formularios ni claves de sesión.
"""
import argparse
import hashlib
import json
import sys
import io
import re
import zipfile
import datetime
from pathlib import Path
from urllib.parse import urljoin

DWES = Path("/datos/RafaelAlberti/RafaelAlberti26_27/Modulos/DWES/00-recursos-comunes/99-profesor/automatizacion-moodle")
sys.path.insert(0, str(DWES))
from importar_hoja import session
from inspeccionar_actividad import BASE
from bs4 import BeautifulSoup


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--curso", type=int, default=930)
    parser.add_argument("--inspeccionar-recursos", action="store_true")
    parser.add_argument("--actualizar-zip", action="store_true")
    args = parser.parse_args()
    opener, fetch = session(DWES / "downloaded-haar")
    final, html, _ = fetch(BASE + f"/course/view.php?id={args.curso}")
    if "/course/view.php" not in final:
        raise RuntimeError("No se ha abierto el curso solicitado")
    soup = BeautifulSoup(html, "html.parser")
    print("CURSO", soup.title.get_text(" ", strip=True))
    if args.actualizar_zip:
        update_zip(opener, fetch)
        return
    for section in ([] if args.inspeccionar_recursos else soup.select("li.section, section.section")):
        title = section.select_one(".sectionname, .section-title")
        resources = []
        for activity in section.select("li.activity"):
            anchor = activity.select_one("a.aalink") or activity.select_one("a[href*='/mod/']")
            if anchor:
                resources.append({"nombre": anchor.get_text(" ", strip=True),
                                  "url": urljoin(BASE + "/", anchor.get("href", "")),
                                  "id": activity.get("id"),
                                  "oculto": "dimmed" in str(anchor.get("class", []))})
        if title or resources:
            print(json.dumps({"seccion": section.get("id"), "titulo": title.get_text(" ", strip=True) if title else "",
                              "recursos": resources}, ensure_ascii=False))
    edit = [urljoin(BASE + "/", a["href"]) for a in soup.select("a[href]")
            if "edit=on" in a["href"]]
    print("Edición disponible:", bool(edit))
    if args.inspeccionar_recursos:
        for kind, cmid in [("assign", 492248), ("resource", 493228), ("folder", 455701), ("folder", 491559)]:
            _, page_html, _ = fetch(BASE + f"/mod/{kind}/view.php?id={cmid}")
            doc = BeautifulSoup(page_html, "html.parser")
            main = doc.select_one("#region-main") or doc
            files = []
            for a in main.select("a[href]"):
                link = urljoin(BASE + "/", a["href"])
                if "/pluginfile.php/" in link:
                    files.append({"nombre": a.get_text(" ", strip=True), "url": link})
            print(json.dumps({"tipo": kind, "cmid": cmid, "archivos": files}, ensure_ascii=False))
            if kind == "assign":
                for item in files:
                    if item["nombre"] == "01-primer-clasificador-titanic-moodle.zip":
                        with opener.open(item["url"], timeout=90) as response:
                            data = response.read()
                        local = Path("03-machine-learning/03-practicas/01-primer-clasificador-titanic-moodle.zip").read_bytes()
                        oldzip, newzip = zipfile.ZipFile(io.BytesIO(data)), zipfile.ZipFile(io.BytesIO(local))
                        print("ZIP MISMO CONTENIDO", set(oldzip.namelist()) == set(newzip.namelist()) and
                              all(oldzip.read(n) == newzip.read(n) for n in newzip.namelist()))
                        print("ZIP DIFERENCIAS", [n for n in newzip.namelist()
                                                 if n not in oldzip.namelist() or oldzip.read(n) != newzip.read(n)])
            if kind == "resource":
                urls = set(re.findall(r'https?[^"<> \\\\]+/pluginfile\.php/[^"<> \\\\]+', page_html))
                print("RUTAS FAQ", [u.replace("&amp;", "&") for u in urls])
                with opener.open(BASE + f"/mod/resource/view.php?id={cmid}", timeout=90) as response:
                    content = response.read()
                    print("FAQ TIPO", response.headers.get("Content-Type"))
                try:
                    remote_nb = json.loads(content)
                    local_nb = json.loads(Path("02-tratamiento-datos/03-practicas/ejercicios_seleccionados/00-FAQ-Repaso-pandas.ipynb").read_text())
                    source = lambda nb: [(c["cell_type"], "".join(c["source"])) for c in nb["cells"]]
                    print("FAQ fuentes coinciden:", source(remote_nb) == source(local_nb))
                except (ValueError, KeyError):
                    print("FAQ no es descarga directa; precisa inspeccionar formulario para verificar su archivo.")
            if cmid == 455701:
                for item in files:
                    filename = item["nombre"]
                    if filename in ("00b-manual-pixi-pia.md", "00c-manual-conda-pia.md"):
                        with opener.open(item["url"], timeout=90) as response:
                            data = response.read()
                        local = Path("02-tratamiento-datos/01-teoria") / filename
                        print("MANUAL", filename, "coincide:", data == local.read_bytes())
            if kind == "assign":
                text = main.get_text(" ", strip=True)
                # Solo introducción de la actividad; no datos de entregas.
                intro = main.select_one("#intro")
                print("INTRO", intro.get_text(" ", strip=True) if intro else "sin intro")
        _, form_html, _ = fetch(BASE + "/course/modedit.php?update=492248&return=1")
        from sustituir_adjuntos import form_from_html, configurations
        form = form_from_html(form_html)
        fields = dict(form["fields"])
        print("FORMULARIO TAREA", json.dumps({k: v for k, v in fields.items()
                                             if k in ("name", "course", "coursemodule", "visible", "grade[modgrade_type]", "grade[modgrade_point]")}, ensure_ascii=False))
        print("GESTORES", [(name, sorted(value.keys())) for name, value in configurations(form_html)
                            if name == "form_filemanager"])


def update_zip(opener, fetch):
    from sustituir_adjuntos import form_from_html, configurations, projection, draft_request, published_files
    from importar_hoja import upload_file
    cmid = 492248
    name = "01-primer-clasificador-titanic-moodle.zip"
    local = Path("03-machine-learning/03-practicas") / name
    sources = local.read_bytes()
    with zipfile.ZipFile(io.BytesIO(sources)) as bundle:
        expected = {"01-primer-clasificador-titanic.ipynb", "titanic.csv",
                    "01-primer-clasificador-LEEME.md", "05b-primeros-clasificadores.md"}
        if set(bundle.namelist()) != expected or bundle.testzip() is not None:
            raise RuntimeError("Paquete local inesperado")
    url = BASE + f"/course/modedit.php?update={cmid}&return=1"
    final, html, _ = fetch(url)
    form = form_from_html(html)
    fields = dict(form["fields"])
    if fields.get("course") != "930" or fields.get("name") != "Primer clasificador: Titanic":
        raise RuntimeError("No corresponde a la actividad autorizada")
    settings_before = projection(form)
    old = published_files(opener, fetch, cmid, [name])[name]
    if old == sources:
        print("ZIP ya idéntico. No se modifica nada.")
        return
    # Cambio permitido: retirar únicamente logística docente del LEEME.
    oldzip, newzip = zipfile.ZipFile(io.BytesIO(old)), zipfile.ZipFile(io.BytesIO(sources))
    changed = {n for n in expected if n not in oldzip.namelist() or oldzip.read(n) != newzip.read(n)}
    if set(oldzip.namelist()) != expected or changed != {"01-primer-clasificador-LEEME.md"}:
        raise RuntimeError("Diferencias adicionales: revisar antes de guardar")
    evidence = Path(__file__).parent / ("evidencias-" + datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    evidence.mkdir(exist_ok=False)
    (evidence / "antes.zip").write_bytes(old)
    audit = {"curso": 930, "cmid": cmid, "estado": "preparando", "archivo": name,
             "sha256_antes": hashlib.sha256(old).hexdigest(), "sha256_local": hashlib.sha256(sources).hexdigest(),
             "cambio": "LEEME sin logística docente; resto de archivos sin cambios"}
    def save():
        (evidence / "operacion.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
    save()
    manager = next(value for key, value in configurations(html)
                   if key == "form_filemanager" and str(value.get("itemid")) == fields["introattachments"])
    config = {**manager, **manager["filepicker"], "itemid": fields["introattachments"]}
    config.setdefault("env", "filemanager")
    draft = draft_request(opener, "list", config["itemid"], fields["sesskey"], filepath="/")
    draft_files = [item for item in draft.get("list", []) if item.get("filename") == name]
    if len(draft_files) != 1 or draft_files[0].get("filepath") != "/":
        raise RuntimeError("Adjunto no único en borrador")
    draft_request(opener, "delete", config["itemid"], fields["sesskey"], filepath="/", filename=name)
    uploaded = upload_file(opener, config, fields["sesskey"], name, sources)
    if str(uploaded) != str(config["itemid"]):
        raise RuntimeError("Área de subida distinta de la esperada")
    _, current_html, _ = fetch(url)
    if projection(form_from_html(current_html)) != settings_before:
        raise RuntimeError("Cambio concurrente de configuración")
    if published_files(opener, fetch, cmid, [name])[name] != old:
        raise RuntimeError("Cambio concurrente del archivo publicado")
    button = next(b for b in form["buttons"] if b["name"] == "submitbutton")
    action = urljoin(final, form["attrs"].get("action", ""))
    audit["estado"] = "guardando"
    save()
    saved_url, _, _ = fetch(action, list(form["fields"]) + [("submitbutton", button.get("value", "Guardar cambios y mostrar"))])
    if "/course/modedit.php" in saved_url:
        audit["estado"] = "requiere_revision_formulario"
        save()
        raise RuntimeError("Formulario no completado")
    after = published_files(opener, fetch, cmid, [name])[name]
    (evidence / "publicado.zip").write_bytes(after)
    audit["sha256_publicado"] = hashlib.sha256(after).hexdigest()
    _, after_html, _ = fetch(url)
    settings_after = projection(form_from_html(after_html))
    audit["configuracion_sin_cambios"] = settings_after == settings_before
    audit["estado"] = "publicacion_verificada" if after == sources and settings_after == settings_before else "verificacion_no_coincidente"
    save()
    if audit["estado"] != "publicacion_verificada":
        raise RuntimeError("Comprobar publicación y controles")
    print("ZIP actualizado y descargado de nuevo: SHA-256 idéntico.")
    print("Configuración de actividad conservada; sin operaciones de calificación ni nuevas actividades.")
    print("Evidencias privadas:", evidence)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("ERROR:", type(exc).__name__, "— ejecución interrumpida; consultar evidencias si llegó a guardar.")
        if hasattr(exc, "code"):
            print("Código HTTP:", exc.code)
        sys.exit(1)
