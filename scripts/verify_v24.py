from pathlib import Path
import csv, json
from decimal import Decimal, ROUND_HALF_UP
root = Path(__file__).resolve().parents[1] / "results/v24"

def rows(name):
    with (root / name).open(encoding="utf-8-sig") as f:
        return list(csv.reader(f, delimiter=";"))[1:]

scores = rows("300-puan.csv")
plan = json.loads((root/"plan.json").read_text("utf8"))
examples = json.loads((root/"eslesen.json").read_text("utf8"))
assert len(plan) == len(examples) == 30
assert all(len(examples[t["task"]]) == 3 and sorted(t["order"]) == [0,1,2] for t in plan)
assert len(rows("14-model.csv")) == 14 and len(rows("genel.csv")) == 18
full = rows("tam-kosu.csv")
assert len(full) == 230 and len(scores) == 300
assert len({(r[0],r[2],r[3]) for r in scores}) == 300
for idx,(m,expected) in enumerate([("Base","8.67 25.67 35.46 34.17 60.25"),("Alican","50.25 31.33 46.67 42.33 70.33")]):
    for label,target in zip(["Örneksiz","Genel × 1","Eşleşen × 1","Genel × 3","Eşleşen × 3"],expected.split()):
        group = {r[0]:Decimal(r[4].replace(",", ".")) for r in scores if r[2:4] == [m,label]}
        assert group.keys() == examples.keys()
        assert (sum(group.values())/30).quantize(Decimal(".01"),rounding=ROUND_HALF_UP) == Decimal(target)
        if label == "Örneksiz":
            lookup = {(r[0],r[1]): Decimal(r[2+idx].replace(",", ".")) for r in full}
            assert all(group[t["task"]] == lookup[t["task"],t["variant"]] for t in plan)
print("v2.4 | 14 models | 300 records | 60 baseline matches | 90 examples")
