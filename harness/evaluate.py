"""Evaluate a reviewed local submission only. Requires isolated Docker."""
import ast, re, argparse, json
from pathlib import Path
import checks as c

def extract(k,a):
 n=c.names[int(k[1:])-1];ts=k in ('K04','K07')
 sig=(r'^[ \t]*(?:export\s+)?(?:default\s+)?(?:async\s+)?(?:function|const|var|let)\s+' if ts else r'^(?:async\s+)?def\s+')+n+r'\b'
 # An unclosed final fence ends at EOF. No syntax completion or import removal.
 blocks=re.findall(r'^[ \t]*(?:\x60{3}|~~~)[^\n]*\n(.*?)(?:^[ \t]*(?:\x60{3}|~~~)[ \t]*\r?$|\Z)',a,re.M|re.S)
 for b in blocks or [a]:
  if not re.search(sig,b,re.M):continue
  if not ts:
   try:
    if not any(isinstance(v,(ast.FunctionDef,ast.AsyncFunctionDef)) and v.name==n for v in ast.parse(b).body):continue
   except SyntaxError:pass
  return b

def isolate(k,a):
 name=c.names[int(k[1:])-1]
 ts=k in ('K04','K07')
 sig=r'\b'+(r'(?:function|const|let|var)' if ts else 'def')+r'\s+'+name+r'\b'
 blocks=re.findall(r'\x60{3}[^\n]*\n(.*?)(?:\x60{3}|\Z)',a,re.S)
 for block in blocks or [a]:
  match=re.search(sig,block)
  if not match:continue
  boundary=(r'^(?://\s*(?:\d+[.)]\s*)?(?:test|regresyon|örnek)|(?:describe|it|test|assert|console\.log)\s*\(|(?:function|const)\s+test)' if ts else
   r"""^(?:def test|def run_tests|class Test|if __name__|assert\s|print\(|#\s*(?:test|regresyon|örnek|boş girdi)|test\w*\()""")
  stop=re.compile(boundary,re.M|re.I).search(block,match.end())
  src=block[:stop.start()] if stop else block
  if not ts:
   try:
    tree=ast.parse(src)
    if not any(isinstance(n,ast.FunctionDef) and n.name==name for n in tree.body):continue
    lines=src.splitlines(keepends=True)
    for n in tree.body:
     if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call):
      lines[n.lineno-1:n.end_lineno]=['']*(n.end_lineno-n.lineno+1)
    src=''.join(lines)
   except SyntaxError:pass
  return src

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("task",choices=["K%02d"%n for n in range(1,9)])
    parser.add_argument("file",type=Path)
    args=parser.parse_args()
    source=extract(args.task,args.file.read_text("utf8"))
    def evaluate(src):
        return c.execute(args.task,src) if src else {"status":"missing_function"}
    print(json.dumps({"direct":evaluate(source),"isolated":evaluate(isolate(args.task,source) if source else None)}))
