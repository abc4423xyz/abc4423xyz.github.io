
import json
from pathlib import Path

import bibtexparser
from bibtexparser.bparser import BibTexParser
from bibtexparser.customization import convert_to_unicode, splitname

ROOT = Path(__file__).resolve().parents[1]

BIB_PATH = ROOT / "_data" / "references.bib"
JSON_PATH = ROOT / "_data" / "references.json"


# ========================================
# Generate short citation
# ========================================

def make_citation(author, year):

    authors = author.split(" and ") if author else []

    surnames = []

    for name in authors:
        parts = splitname(name.strip())

        surname = " ".join(
            parts["von"] + parts["last"]
        )

        surnames.append(surname)

    if len(surnames) == 0:
        citation = "Unknown"

    elif len(surnames) == 1:
        citation = surnames[0]

    elif len(surnames) == 2:
        citation = f"{surnames[0]} & {surnames[1]}"

    else:
        citation = f"{surnames[0]} et al."

    return f"{citation} ({year})"


# ========================================
# Read BibTeX
# ========================================

parser = BibTexParser(common_strings=True)
parser.customization = convert_to_unicode

with BIB_PATH.open("r", encoding="utf-8") as f:
    database = bibtexparser.load(f, parser=parser)


# ========================================
# Convert to JSON
# ========================================

references = {}

fields = [
    "author",
    "title",
    "journal",
    "year",
    "volume",
    "number",
    "pages",
    "doi",
    "publisher"
]

for entry in database.entries:

    key = entry["ID"]

    references[key] = {
        field: entry.get(field, "")
        for field in fields
    }

    references[key]["citation"] = make_citation(
        entry.get("author", ""),
        entry.get("year", "")
    )


# ========================================
# Save JSON
# ========================================

with JSON_PATH.open("w", encoding="utf-8") as f:
    json.dump(
        references,
        f,
        indent=2,
        ensure_ascii=False
    )

print(f"Converted {len(references)} references.")
print(f"Saved to: {JSON_PATH}")
