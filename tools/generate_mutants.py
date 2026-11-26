"""Generate first-order mutants: exactly one original statement per file."""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[1]
SITES = [
    ("total = 0", "total = 1"),
    ("count = 0", "count = 1"),
    ("for weight in weights:", "for weight in weights[:-1]:"),
    ("if weight > 5:", "if weight >= 5:"),
    ("total += 12", "total += 13"),
    ("total += 6", "total += 7"),
    ("count += 1", "count += 0"),
    ("if express:", "if not express:"),
    ("total += 20", "total += 21"),
    ("total += 5", "total += 6"),
    ("discount = 0", "discount = 1"),
    ("if count >= 3:", "if count > 3:"),
    ("discount = 4", "discount = 5"),
    ("subtotal = total - discount", "subtotal = total + discount"),
    ("fee = max(subtotal, 0)", "fee = min(subtotal, 0)"),
    ("return fee", "return fee + 1"),
]
def main():
    source = (ROOT / "hw6/shipping.py").read_text()
    out = ROOT / "hw6/mutants"
    out.mkdir(exist_ok=True)
    records = []
    for i, (before, after) in enumerate(SITES, 1):
        lines = source.splitlines(keepends=True)
        indices = [j for j, line in enumerate(lines) if line.strip() == before]
        assert len(indices) == 1
        j = indices[0]
        lines[j] = lines[j].replace(before, after)
        changed = "".join(lines)
        ident = f"M{i:02d}"
        compile(changed, ident, "exec")
        (out / f"{ident}.py").write_text(changed)
        records.append(dict(id=ident, line=j+1, before=before, after=after))
    (out / "manifest.json").write_text(json.dumps(records, indent=2)+'\n')
    print(f"Generated {len(records)} first-order mutants.")
if __name__ == "__main__":
    main()
