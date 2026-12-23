"""Sequential reference client for a local llama.cpp endpoint. No calls by default."""
import argparse
import http.client
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def rows(name):
    with (ROOT / "data" / (name + ".jsonl")).open(encoding="utf8") as f:
        yield from map(json.loads, f)


def jobs():
    for t in rows("text"):
        for mode, key in [("gündelik","casual"), ("yapılandırılmış","formal")]:
            yield t["task"], mode, [t["context"] + "\n\n" + t[key]]
    for t in rows("tools"):
        yield t["id"], "tool", []
    for i,t in enumerate(rows("workflows")):
        modes = ["multi","single"] if i % 2 == 0 else ["single","multi"]
        for mode in modes:
            yield t["id"], mode, t["turns"] if mode == "multi" else [t["single"]]


def generate(messages, schema, port):
    payload = dict(messages=messages, max_tokens=300 if schema else 2048,
                   temperature=0, seed=42, repeat_penalty=1.0, cache_prompt=False,
                   chat_template_kwargs={"enable_thinking": False})
    if schema:
        payload["response_format"] = {"type":"json_object","schema":schema}
    conn = http.client.HTTPConnection("127.0.0.1",port,timeout=600)
    try:
        conn.request("POST","/v1/chat/completions",json.dumps(payload),
                     {"Content-Type":"application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise RuntimeError(response.status)
        msg = json.load(response)["choices"][0]["message"]
        s = msg.get("content") or ""
        return s.partition("</think>")[2].strip() if "<think>" in s else s
    finally:
        conn.close()


def agent(task, port):
    with subprocess.Popen(["node",str(ROOT/"harness/tools.mjs")],stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE,text=True,encoding="utf8") as proc:
        def rpc(**kwargs):
            print(json.dumps(kwargs),file=proc.stdin,flush=True)
            result=json.loads(proc.stdout.readline())
            if "error" in result:
                raise ValueError(result["error"])
            return result
        try:
            pkt=rpc(op="start",id=task)
            for i in range(8):
                m=pkt["messages"]
                history=[dict(role="user",content=m[0]["content"]+"\n\n"+m[1]["content"])]+m[2:]
                raw=generate(history,pkt["format"],port)
                try:
                    choice=json.loads(raw)
                except ValueError:
                    break
                if not isinstance(choice,dict) or set(choice)!={"tool","arg"} or not isinstance(choice["arg"],str):
                    break
                if choice["tool"]=="final":
                    return choice["arg"],rpc(op="state")["trace"]
                if i==7 or choice["tool"] not in pkt["format"]["properties"]["tool"]["enum"]:
                    break
                pkt=rpc(op="act",**choice)
            return "",rpc(op="state")["trace"]
        finally:
            proc.stdin.close()


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--port",type=int,default=8080)
    cli.add_argument("--task")
    cli.add_argument("--run",action="store_true",help="Send to a separately started local server")
    args=cli.parse_args()
    for task,mode,prompts in jobs():
        if args.task and args.task!=task:
            continue
        out=dict(task=task,mode=mode,prompts=prompts)
        if args.run:
            if mode=="tool":
                out["answer"],out["steps"]=agent(task,args.port)
            else:
                history=[]
                for text in prompts:
                    history.append(dict(role="user",content=text))
                    history.append(dict(role="assistant",content=generate(history,None,args.port)))
                out["history"]=history
        print(json.dumps(out,ensure_ascii=False),flush=True)


if __name__=="__main__":
    main()
