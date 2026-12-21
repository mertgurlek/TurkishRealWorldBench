"""Check the public TR100 tables offline. Run without -O."""
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
CAP = {"N": 100, "K": 40, "U": 40, "A": 10, "B": 0}


def read(path):
    return [json.loads(line) for line in (ROOT / path).read_text("utf8").splitlines()]


def verify():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    text = read("data/text.jsonl")
    tools = read("data/tools.jsonl")
    rubrics = read("data/rubrics.jsonl")
    with (ROOT / "results/leaderboard.csv").open(encoding="utf8", newline="") as f:
        board = list(csv.DictReader(f))
    models = {m["id"] for m in board}
    assert len(models) == len(board) == 13
    cases = {(t["task"], v) for t in text for v in ("gündelik", "yapılandırılmış")}
    cases.update((t["id"], "tool") for t in tools)
    assert len(text) == 100 and len(tools) == 30 and len(cases) == 230
    weights = {t["task"]: [c["weight"] for c in t["parts"]] for t in rubrics}
    assert len(weights) == len(rubrics) == 130
    assert all(sum(w) == 100 for w in weights.values())
    assert sum(len(weights[t["task"]]) for t in text) == 412
    rows = read("results/scores.jsonl")
    index = {(x["model"], x["task"], x["variant"]): x for x in rows}
    assert len(index) == len(rows) == 2990
    assert set(index) == {(m, t, v) for m in models for t, v in cases}
    totals = defaultdict(list)
    for (model, task, variant), row in index.items():
        track = "tools" if variant == "tool" else "text"
        for judge in ("neon", "terra"):
            vote = row[judge]
            notes = vote["notes"]
            assert len(notes) == len(weights[task])
            assert all(type(n) is int and 0 <= n <= 4 for n in notes)
            raw = sum(n * w for n, w in zip(notes, weights[task])) / 4
            assert raw == vote["raw"], (model, task, variant, judge)
            assert vote["score"] == min(raw, CAP[vote["flag"]])
            totals[model, track + "_" + judge].append(vote["score"])
    for m in board:
        for field in ("text_neon", "tools_neon", "text_terra", "tools_terra"):
            value = mean(totals[m["id"], field])
            assert abs(value - float(m[field])) < 1e-8, (m["id"], field, value)
        print(f"{m['name']:30} {float(m['text_neon']):6.2f} {float(m['tools_neon']):6.2f}")
    for example in read("results/examples.jsonl"):
        key = example["model"], example["task"], example["variant"]
        assert example["neon"] == index[key]["neon"]["score"]
    print("OK | 130 tasks | 2990 rows | 5980 scores | 52 model means")


if __name__ == "__main__":
    verify()
