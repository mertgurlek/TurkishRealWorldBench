import re
def repetition(text):
    # Require four consecutive equivalent blocks, at least 480 characters total.
    # Preserve numeric constants in code, only ignore ordered-list indices.
    if len(text)<480:return None
    tail=re.sub(r'(?m)^[ \t]*\d+[.)][ \t]+','- ',text[-10000:])
    tail=re.sub(r'\s+',' ',tail)
    for end in range(len(tail),max(479,len(tail)-128),-1):
        target=tail[end-20:end]
        start=max(0,end-20-2048)
        pos=tail.rfind(target,start,end-20)
        while pos>=start:
            width=end-20-pos
            if width*4>end:break
            count=max(4,(480+width-1)//width)
            if width*count<=end and tail[end-width*count:end]==tail[end-width:end]*count:
                return dict(period=width,count=count,characters=width*count)
            pos=tail.rfind(target,start,pos)
    return None
