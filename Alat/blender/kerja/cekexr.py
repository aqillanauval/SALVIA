import bpy,sys,os,numpy as np
A=sys.argv[sys.argv.index('--')+1:];d=A[0]
for f in sorted(os.listdir(d)):
    if not f.endswith('.exr'): continue
    i=bpy.data.images.load(os.path.join(d,f));w,h=i.size;a=np.empty(w*h*4,'f');i.pixels.foreach_get(a);a=a.reshape(h,w,4);l=a[...,:3].mean(2)
    print(f,w,h,'nan',int(np.isnan(l).sum()),'maks %.2f rata %.3f nol %.2f'%(np.nanmax(l),np.nanmean(l),(l<=1e-4).mean()),flush=True)
    b=np.clip(np.nan_to_num(a[...,:3])*.9,0,1)**(1/2.2);k=max(1,w//1024);b=b[::k,::k];o=bpy.data.images.new('o',b.shape[1],b.shape[0]);z=np.ones((*b.shape[:2],4),'f');z[...,:3]=b;o.pixels.foreach_set(z.ravel());o.filepath_raw=os.path.join(A[1],f[:-4]+'.png');o.file_format='PNG';o.save();bpy.data.images.remove(i)
