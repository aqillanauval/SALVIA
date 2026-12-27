import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import importlib;n,l=sys.argv[-2:];sys.argv=[sys.argv[0]]
for mod in(importlib.import_module(n),):
    mod.susun();o=mod.R.objek(l);P=o.data.polygons;D=sorted(((p.area,tuple(round(x,1) for x in p.center),tuple(round(x) for x in p.normal),o.data.materials[p.material_index].name) for p in P),reverse=True)
    T=sum(d[0] for d in D);print(l,round(T),len(D));[print('  %.0f'%d[0],*d[1:]) for d in D[:22]];B={}
    for d in D:B[d[3]]=B.get(d[3],0)+d[0]
    print(sorted(((round(v),k) for k,v in B.items()),reverse=True)[:12],flush=True)
