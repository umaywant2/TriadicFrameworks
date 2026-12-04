#!/usr/bin/env python3
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "docs/Resilience_Checker/Paradox_Resilience_Checker_Round2.md"
DEST = ROOT / "docs/Canon/Paradoxes/Round2/paradoxes"
INDEX = ROOT / "docs/Canon/Paradoxes/Round2/index.md"

text = SRC.read_text(encoding="utf-8")
pattern = re.compile(r"(?m)^# .*?\*\*Paradox (?:Resilience Input|Candidate) #(\d+)\s+—\s+(.+?)\*\*.*$")
matches = list(pattern.finditer(text))
if len(matches) != 60:
    raise SystemExit(f"Expected 60 numbered occurrences, found {len(matches)}")

DEST.mkdir(parents=True, exist_ok=True)
for old in DEST.glob("*.md"):
    old.unlink()

def slugify(title: str) -> str:
    title = re.sub(r"\([^)]*\)", "", title)
    title = title.replace("’", "").replace("'", "").replace("“", "").replace("”", "")
    title = re.sub(r"[^A-Za-z0-9]+", "-", title).strip("-").lower()
    return title or "paradox"

rows = []
for i, m in enumerate(matches):
    number = int(m.group(1))
    raw_title = re.sub(r"\s+", " ", m.group(2)).strip()
    end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    block = text[m.start():end].rstrip()
    # Remove conversational material between completed occurrence and next numbered heading.
    out = f"<!-- Extracted occurrence {number} from Paradox_Resilience_Checker_Round2.md. -->\n\n{block}\n"
    filename = f"{number:03d}-{slugify(raw_title)}.md"
    (DEST / filename).write_text(out, encoding="utf-8")
    rows.append((number, raw_title, filename))

index = [
    "# Round 2 Paradox Occurrences",
    "",
    "This index preserves all 60 numbered occurrences from `docs/Resilience_Checker/Paradox_Resilience_Checker_Round2.md`, including repeated topics and alternate analyses.",
    "",
    "| Occurrence | Source title | File |",
    "|---:|---|---|",
]
for number, title, filename in rows:
    index.append(f"| {number} | {title} | [{filename}](paradoxes/{filename}) |")
index += [
    "",
    "## Extraction policy",
    "",
    "- Every numbered occurrence is preserved independently.",
    "- Repeated titles are retained under their original occurrence numbers.",
    "- No topic-level deduplication is performed in this canon folder.",
    "- The combined source remains the provenance record.",
    "",
]
INDEX.write_text("\n".join(index), encoding="utf-8")
print(f"Extracted {len(rows)} occurrences to {DEST}")
