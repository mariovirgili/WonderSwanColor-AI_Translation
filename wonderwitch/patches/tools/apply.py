# Writes the English strings of tr.py into your own copy of each No-Intro dump.
# usage: python3 apply.py <omiyage|trap|poker> <original rom> <output rom>
import sys, tr
T={'omiyage':tr.OMI,'trap':tr.TRAP,'poker':tr.POK}[sys.argv[1]]
d=bytearray(open(sys.argv[2],'rb').read()); orig=bytes(d)
for o,en in T.items():
    n=0
    while orig[o+n]!=0: n+=1
    j=o+n
    while j<len(orig) and orig[j]==0: j+=1
    b=en.encode('cp932'); assert len(b)<=j-o-1, (hex(o),en)
    d[o:o+max(n,len(b))+1]=b+b'\0'*(max(n,len(b))+1-len(b))
open(sys.argv[3],'wb').write(d)
