import re,sys
def strings(d,start,end):
    out=[];i=start
    while i<end:
        j=i;s=b''
        while j<end:
            c=d[j]
            if (0x81<=c<=0x9f or 0xe0<=c<=0xfc) and j+1<end and 0x40<=d[j+1]<=0xfc and d[j+1]!=0x7f: s+=d[j:j+2]; j+=2
            elif 0x20<=c<0x7f or 0xa1<=c<=0xdf or c in (0x0a,0x0d): s+=d[j:j+1]; j+=1
            else: break
        if j>i:
            try:
                t=s.decode('cp932')
                if re.search(r'[぀-ヿ一-鿿｡-ﾟ]',t) and len(t)>=2 and d[j]==0: out.append((i,t))
            except: pass
            i=j
        else: i+=1
    return out
if __name__=='__main__':
    d=open(sys.argv[1],'rb').read()
    end=len(d)-0x10000
    r=strings(d,0,end)
    for o,t in r: print(hex(o),repr(t))
    print(len(r))
