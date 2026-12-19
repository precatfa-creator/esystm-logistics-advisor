from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
name = "esystm-logistics-advisor"
a, b = [root / p / "skills" / name / "SKILL.md" for p in (".agents", ".claude")]
assert a.read_bytes() == b.read_bytes(), "Client copies differ"
body = a.read_text(encoding="utf-8")
assert body.startswith("---\nname: " + name + "\ndescription: ")
for doc in (root / "library").glob("*.md"):
    txt = doc.read_text(encoding="utf-8")
    assert "INVENTORY_" not in txt, f"Unresolved placeholder: {doc}"
    for link in re.findall(r'\]\(([^):]+)\)', txt):
        assert (doc.parent / link.split("#", 1)[0]).is_file(), (doc.name, link)
pdfs = sorted((root / "library" / "full-text").glob("*.pdf"))
assert pdfs
for pdf in pdfs:
    with pdf.open("rb") as f:
        assert f.read(5) == b"%PDF-", pdf.name
print(f"Validated both identical entrypoints, local links, and {len(pdfs)} PDF headers.")
