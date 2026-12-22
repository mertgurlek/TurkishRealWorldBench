"""Recalculate the second study using only anonymous criterion grades."""
import csv
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    return [json.loads(s) for s in (ROOT / path).read_text("utf8").splitlines()]


def table(name):
    with (ROOT / "results" / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f, delimiter=";"))[1:]


def rounded(x):
    return str(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)).replace(".", ",")


def score(votes, weights):
    assert sum(weights.values()) == 100
    totals = []
    for ballot in votes:
        assert ballot.keys() == weights.keys()
        assert all(type(v) is int and 0 <= v <= 4 for v in ballot.values())
        totals.append(sum(weights[k] * v for k, v in ballot.items()) / 4)
    gap = max(abs(votes[0][k] - votes[1][k]) for k in weights)
    assert len(votes) == 2 + int(abs(totals[0] - totals[1]) > 10 or gap >= 2)
    return median(totals)


def verify():
    if not __debug__:
        raise RuntimeError("Run without -O")
    tasks = {t["id"]: t for t in rows("data/workflows.jsonl")}
    board = {r[0]: r for r in csv.reader((ROOT / "results/leaderboard.csv").read_text("utf8").splitlines())}
    models = ['DeepSeek', 'Luna', 'Haiku', 'TRGemma', 'Qwen', 'T1', 'Talimat', 'Gemma4B', 'Bilge', 'Cult4', 'CultE2', 'Cult1', 'Kumru']
    pairs = table("TR100-156.csv")
    roles = table("TR100-104.csv")
    common = table("TR100-comparison.csv")
    assert (len(tasks), len(pairs), len(roles), len(common)) == (12, 156, 104, 13)
    by_pair = {(x[0], x[1]): x for x in pairs}
    by_turn = {(x[0], x[1], int(x[2])): x for x in roles}
    summaries = {x[0]: x for x in common}
    scores = {}
    repeats = 0
    for row in rows("results/workflows.jsonl"):
        model, k = row["model"], row["task"]
        assert (model, k) not in scores
        name = board[model][1]
        w = tasks[k]["weights"]
        a, b = [score(row[key], w) for key in ("single", "last")]
        arch = score(row["conversation"], w) if k.startswith("M") else b
        final = arch
        if k.startswith("P"):
            turns = [score(v, w) for v in row["turns"]]
            assert len(turns) == 4
            for i, value in enumerate(turns, 1):
                assert by_turn[name, k, i][3] == rounded(value)
            final = mean(turns)
        assert (a, b, final) == (row["single_score"], row["last_score"], row["final_score"])
        record = by_pair[name, k]
        assert record[4:10] == list(map(rounded, (a, b, arch, final, final-a, final-b)))
        assert record[10:12] == ["8192" if u in row["replay"] else "ana" for u in ("single", "multi")]
        repeats += len(row["replay"])
        scores[model, k] = a, b, final
    assert len(scores) == 156 and repeats == 76
    for model in models:
        name = board[model][1]
        values = [scores[model, k] for k in tasks]
        single, old, final = map(mean, zip(*values))
        groups = [mean(scores[model, k][2] for k in tasks if k in keys) for keys in
                  ({"K01","K02","K03","K04"}, {"K05","K06","K07","K08"}, {"M01","M02"}, {"P01","P02"})]
        expected = [*map(float, board[model][2:4]), single, old, final, final-single, *groups]
        assert summaries[name][1:] == list(map(rounded, expected)), name
    print("OK | 12 tasks | 156 pairs | 104 role turns | 76 replays | 13 shared models")


if __name__ == "__main__":
    verify()
