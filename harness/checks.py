"""Isolated functional evidence for the eight TR100 code cases."""
import json, re, subprocess, secrets
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PY="python:3.11-slim@sha256:d53230baf257e695b3d3096b8bfe47bb24ebde171eb74b9d3c5164cf017849cf"
TS="node:24-slim@sha256:57701ab7c5e907b8a28c043c4ae5dad66156fc2016bc05602f07d688cf2c0202"
names="summarize due paired filterPublications route export href final".split()

def cases(k):
    if k=='K01':
        header='task,model,score\n'
        valid='a,x,0\nb,x,100\na,y,1.25\n'
        return [([header],{}),([header+valid],{'x':[50,2],'y':[1.25,1]}),
                (['\ufeff'+header+'\n'+valid],{'x':[50,2],'y':[1.25,1]}),
                ([header+'a,x,0.1\nb,x,0.2'],{'x':[0.15,2]})]+[
            ([header+'a,x,1\n'+row],'line3') for row in
            ['b,x,NaN','b,x,-1','b,x,101','b,x','b,x,1,2','a,x,9',',x,1','b,,1']]
    if k=='K02':
        now='2026-01-02T00:00:00Z'
        def item(key,at=now,done=False,updated=now):
            return dict(id=key,due_at=at,done=done,updated_at=updated)
        a,b=item('a'),item('b')
        later=item('c','2026-01-02T00:00:01Z')
        early=item('c','2026-01-02T01:00:00+02:00')
        closed=item('a',done=True)
        old=item('a',done=True,updated='2026-01-01T23:59:00Z')
        return [([xs,now],expected) for xs,expected in [
            ([],[]),([a],['a']),([later],[]),([closed],[]),([b,a],['a','b']),
            ([a,early,b],['c','a','b']),([a,closed],[]),([closed,a],['a']),([a,old],['a'])]]
    if k=='K03':
        def row(t,v,n,m='m'):
            return dict(model=m,task=t,variant=['gündelik','yapılandırılmış'][v],score=n)
        a,b,c,e=row('a',0,60),row('a',1,50),row('b',0,30),row('b',1,70)
        def out(avg,pairs,missing):
            return dict(average=avg,pairs=pairs,incomplete=missing)
        return [([[]],{}),([[a]],{'m':out(None,0,1)}),([[a,b]],{'m':out(-10,1,0)}),
                ([[a,b,c]],{'m':out(-10,1,1)}),([[a,b,c,e]],{'m':out(15,2,0)}),
                ([[e,b,c,a]],{'m':out(15,2,0)}),([[a,a]],'ValueError'),
                ([[a,b,row('a',1,35,'x')]],{'m':out(-10,1,0),'x':out(None,0,1)})]
    if k=='K04':
        items=[dict(id='a',titleTr='Işık',titleEn='Image',tags=['İzmir']),
               dict(id='b',titleTr='Türkiye',tags=['rapor']),dict(id='c',titleTr='',titleEn='',tags=['özet'])]
        return [([items,q,lang],[x for x in items if x['id'] in ids]) for q,lang,ids in [
            ('','tr','abc'),('ışık','tr','a'),('image','en','a'),('izmir ış','tr','a'),
            ('TÜRKiYE','tr','b'),('rapor tür','en','b'),('özet','tr','c'),('ış rapor','tr',''),('.*','tr','')]]
    if k=='K05':
        return [([7,x],y) for x,y in [(None,7),(0,0),(4,4)]]+[([7,x],'ValueError') for x in [-1,'','2','abc',2.5,True,False]]
    if k=='K06':
        return [([rows],'csv') for rows in [[],[['a','b']],[['a,b','c']],[['"','b']],[['a\nb','a\r\nb']],[[None,'b']], [['']], [['a'],['b']]]]
    if k=='K07':
        files=['TR100-Kisa-Ozet.pdf','TR100-Gorev-Rehberi.pdf','Turkce-Asistanlar-TR100.pdf']
        return [([f],'/tr100/'+f) for f in files]+[([f],'RangeError') for f in ['',files[0].lower(),'x.pdf',files[1]+' ']]
    if k=='K08':
        return [([n,f],expected) for n,f,expected in [(40.25,'K',40),(39.75,'K',39.75),(99,'N',99),(0,'N',0),(100,'N',100),(55,'U',40),(16,'A',10),(7,'B',0)]]+[([n,f],'ValueError') for n,f in [(-1,'K'),(101,'A'),('NaN!','N'),('Inf!','N'),(50,'X')]]

def execute(k,source):
    ts=k in ('K04','K07')
    marker=secrets.token_hex(10)
    base=['docker','run','--rm','-i','--network=none','--read-only','--cap-drop=ALL',
          '--security-opt=no-new-privileges','--memory=192m','--cpus=0.5','--pids-limit=24',
          '--user=65534:65534','--log-driver=none','--ulimit','nofile=64:64']
    name=names[int(k[1:])-1]
    tests=cases(k)
    if ts:
        code=source+'\n;\n'+(ROOT/'ts-check.txt').read_text('utf8').replace('FUNCTION_NAME',name).replace('TESTS_JSON',json.dumps(tests,ensure_ascii=False)).replace('MARKER',marker)
        cmd=[TS,'node','--input-type=module-typescript','--experimental-strip-types','-']
    else:
        code=(ROOT/'py-check.txt').read_text('utf8').replace('TESTS_JSON',repr(tests)).replace('FUNCTION_NAME',repr(name)).replace('MARKER',marker).replace('SOURCE_CODE',repr(source))
        cmd=[PY,'python','-I','-B','-']
    cname='tr100-'+marker
    try:
        proc=subprocess.run(base+['--name',cname]+cmd,input=code.encode(),capture_output=True,timeout=18)
    except subprocess.TimeoutExpired:
        subprocess.run(['docker','rm','-f',cname],capture_output=True)
        return {'status':'timeout'}
    if proc.returncode in (125,126,127) or proc.stderr.lower().lstrip().startswith((
        b'docker:', b'failed to connect to the docker', b'cannot connect to the docker daemon',
        b'error during connect', b'failed to connect to the daemon', b'error response from daemon')):
        # A failed Docker invocation is not a failed submission. Never cache it.
        raise RuntimeError(proc.stderr.decode(errors='replace')[:180])
    for line in reversed(proc.stdout.splitlines()):
        if line.startswith(marker.encode()):
            passed=json.loads(line[len(marker):])
            if len(passed)!=len(tests) or not all(type(x)==bool for x in passed):raise ValueError('invalid result')
            return dict(status='tested',passed=sum(passed),total=len(tests),failed=[i for i,x in enumerate(passed,1) if not x])
    subprocess.run(['docker','info','--format','{{.ServerVersion}}'],capture_output=True,timeout=15,check=True)
    return dict(status='load_error',exit=proc.returncode)

def check(k,answer):
    if k=='P02':return {'words':len(answer.split()),'limit':60}
    if k=='P01':
        lines=[x.strip() for x in answer.splitlines() if x.strip()]
        return {'lines':len(lines),'format_ok':len(lines)==3 and all(x.startswith(y) for x,y in zip(lines,['Bulgu:','Kapsam:','Sonraki adım:']))}
    if not k.startswith('K'):return {}
    name=names[int(k[1:])-1]
    blocks=re.findall(r'```[^\n]*\n(.*?)```',answer,re.S)
    for block in blocks or [answer]:
        if re.search(r'\b(?:def|function|const|let|var)\s+'+name+r'\b',block):
            return execute(k,block)
    return {'status':'missing_function'}
