"""Offline v2.3.1 checks. No model, Docker, or network requests."""
import csv
import hashlib
import json
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "harness"))
import checks
import run


def rows(name):
    return list(map(json.loads,(root / name).read_text("utf8").splitlines()))


def sensitivity():
    groups=json.loads((root/"results/audit/groups.json").read_text("utf8"))["rows"]
    clusters={r["task"]:r["cluster"] for r in groups if r.get("source")}
    assert len(clusters)==100 and len(set(clusters.values()))==71
    per_model=defaultdict(lambda:defaultdict(list))
    for r in rows("results/scores.jsonl"):
        if r["variant"]!="tool":
            per_model[r["model"]][clusters[r["task"]]].append(r["neon"]["score"])
    yield ["model","task_mean","session_mean","delta"]
    for model,sessions in sorted(per_model.items()):
        a=mean(x for v in sessions.values() for x in v)
        b=mean(map(mean,sessions.values()))
        yield [model,*[f"{v:.8f}" for v in (a,b,b-a)]]


def verify():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    models={r["id"] for r in rows("data/models.jsonl")}
    assert len(models)==13
    jobs=list(run.jobs())
    assert len(jobs)==254
    a=rows("results/answers.jsonl")
    assert len(a)==2990
    assert {(x["model"],x["task"],x["variant"]) for x in a}=={
        (m,t,v) for m in models for t,v,_ in jobs if v not in ("single","multi")}
    for r in rows("results/examples.jsonl"):
        x=next(x for x in a if x["model"]==r["model"] and x["task"]==r["task"])
        assert x["answer"]==r["answer"] and x["steps"]==r["steps"]
    repeats={(x["model"],x["task"],mode) for x in rows("results/workflows.jsonl") for mode in x["replay"]}
    turns=rows("results/turns.jsonl")
    assert len(turns)==973
    assert {(x["model"],x["task"],x["mode"],x["turn"],x["source"]) for x in turns}=={
        (m,t,v,i,s) for m in models for t,v,p in jobs if v in ("multi","single")
        for i in range(1,len(p)+1) for s in (["base","replay"] if (m,t,v) in repeats else ["base"])}
    assert sum(len(checks.cases(f"K{i:02}")) for i in range(1,9))==76
    assert list(csv.reader((root/"results/session-means.csv").read_text("utf8").splitlines()))==list(sensitivity())
    for line in (root/"SHA256SUMS").read_text("utf8").splitlines():
        digest,path=line.split("  ")
        raw=(root/path).read_bytes()
        if not path.endswith(".pdf"):
            raw=raw.replace(b"\r\n",b"\n")
        assert hashlib.sha256(raw).hexdigest()==digest,path
    print("OK | 2990 records | 973 turns | 76 checks defined | 71 sessions | SHA256SUMS")


if __name__=="__main__":
    verify()
