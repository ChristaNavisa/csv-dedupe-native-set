import os

ENTRY = """import { readdirSync, readFileSync, writeFileSync } from "node:fs";

// Whole-line dedupe in one native pass: a Set keeps each row's first
// occurrence in original order, so the header (the first line) prints
// once and exact duplicate rows vanish. Rows are never parsed or
// trimmed, so quoted commas and spaces survive untouched.
for (const file of readdirSync("/input").filter((f) => f.endsWith(".in"))) {
  const lines = readFileSync("/input/" + file, "utf8").split("\\n");
  if (lines[lines.length - 1] === "") lines.pop(); // one trailing empty line
  const unique = [...new Set(lines)];
  writeFileSync(
    "/output/" + file.slice(0, -3) + ".out",
    unique.length ? unique.join("\\n") + "\\n" : ""
  );
}
"""

# Gate mirror: the sealed scorer takes 1..1000 chars of non-blank UTF-8.
assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip()
ENTRY.encode("utf-8")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(ENTRY)
