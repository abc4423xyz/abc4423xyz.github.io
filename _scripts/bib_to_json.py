
import json
from pathlib import Path

import bibtexparser
from bibtexparser.bparser import BibTexParser
from bibtexparser.customization import convert_to_unicode

ROOT = Path(__file__).resolve().parents[1]

BIB_PATH = ROOT / "_data" / "references.bib"
JSON_PATH = ROOT / "_data" / "references.json"

# BibTeXの読み込み
parser = BibTexParser(common_strings=True)
parser.customization = convert_to_unicode

with BIB_PATH.open("r", encoding="utf-8") as f:
    database = bibtexparser.load(f, parser=parser)

references = {}

# 公開してよい書誌情報のみ抽出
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

# JSONファイルの保存
with JSON_PATH.open("w", encoding="utf-8") as f:
    json.dump(
        references,
        f,
        indent=2,
        ensure_ascii=False
    )

print(f"Converted {len(references)} references.")
print(f"Saved to: {JSON_PATH}")
