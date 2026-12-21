"""Write a reproducible offline kit from the study directory and repository licence."""
import io
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent
FILES = ("DESIGN.md METHOD.md README.md ar.md build.py citation.bib citation.csl.json citation.ris fa.md index.html "
         "results.csv retest.py sample.csv sensitivity.csv sources.json splits.csv test_retest.py").split()


def package():
    stream = io.BytesIO()
    licence = HERE / "LICENSE"
    if not licence.is_file():
        licence = HERE.parents[1] / "LICENSE"
    with zipfile.ZipFile(stream, "w") as archive:
        for name in sorted(FILES + ["LICENSE"]):
            info = zipfile.ZipInfo("Samadi-Retest/" + name, (2026, 12, 21, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            source = licence if name == "LICENSE" else HERE / name
            data = source.read_text(encoding="utf-8").encode("utf-8")
            archive.writestr(info, data, compress_type=zipfile.ZIP_STORED)
    return stream.getvalue()


if __name__ == "__main__":
    with (HERE / "Samadi-Retest.zip").open("xb") as out:
        out.write(package())
