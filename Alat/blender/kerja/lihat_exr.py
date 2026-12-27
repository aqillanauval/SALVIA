import sys,os;sys.path.insert(0,os.getcwd())
from bangun import *
a=sys.argv[sys.argv.index('--')+1:]
A=baca_gambar(a[0]);h,w=A.shape[:2];x,y,s=int(float(a[1])*w),int(float(a[2])*h),int(a[3]);p=A[y:y+s,x:x+s]
d=np.abs(np.diff(A,axis=1)).mean()/max(1e-6,A.mean());print('ukuran',w,h,'rata',A.mean(),'beda tetangga/rata',d)
p=np.clip(p/np.percentile(A,97),0,1)**(1/2.2);g=bpy.data.images.new('x',s,s);g.pixels.foreach_set(np.dstack([p,np.ones((s,s),'f4')]).astype('f4').ravel());g.filepath_raw=a[4];g.file_format='PNG';g.save()
