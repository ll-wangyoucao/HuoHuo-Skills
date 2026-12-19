"""Check this repository's layout, local links, and synthetic sample."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"


def check(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    license_path = ROOT / "LICENSE"
    check(not license_path.is_symlink() and license_path.is_file(), "Missing root LICENSE")
    license_text = license_path.read_text(encoding="utf-8")
    check(license_text.startswith("MIT License\n"), "Expected MIT License")
    count = 0
    for name in ("huohuo-handoff", "huohuo-prompt-refiner"):
        entry = SKILLS / name / "SKILL.md"
        notice = entry.parent / "LICENSE"
        check(not notice.is_symlink() and notice.is_file(), f"Missing standalone license for {name}")
        check(notice.read_text(encoding="utf-8") == license_text, f"License differs for {name}")
        text = entry.read_text(encoding="utf-8")
        parts = text.split("---\n", 2)
        check(len(parts) == 3 and not parts[0] and parts[2].strip(), entry)
        fields = dict(line.split(": ", 1) for line in parts[1].splitlines())
        check(fields.get("name") == name, entry)
        check(1 <= len(fields.get("description", "").strip()) <= 1024, entry)
    for doc in ROOT.rglob("*.md"):
        rel = doc.relative_to(ROOT)
        if ".git" in rel.parts or rel.parts[:2] == ("tests", "runs"):
            continue
        scope = SKILLS / rel.parts[1] if rel.parts[0] == "skills" else ROOT
        text = doc.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith(("https://", "http://", "#")):
                continue
            path = (doc.parent / link.split("#", 1)[0]).resolve()
            check(path.is_relative_to(scope) and path.is_file(), f"{rel} -> {link}")
            count += 1
    sample = ROOT / "examples" / "03-interrupted-recovery"
    with (sample / "inventory.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    check(rows == [["sku", "quantity"], ["A01", "3"], ["B02", "5"]], "CSV data")
    log = (sample / "run.txt").read_text(encoding="utf-8")
    check("job=INV-42 state=exited exit=0 output=inventory.csv rows=2" in log, "job record")
    print(f"OK: 2 skill entries, {count} local links, INV-42 fixture")


if __name__ == "__main__":
    main()
