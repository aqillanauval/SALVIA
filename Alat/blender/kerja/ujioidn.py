import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bangun import *
import time;t=time.time();a=baca_gambar(os.path.join(MODEL,'cahaya','gedung_f_tangga.exr'));b=bersihkan(isi_kosong(a));print('oidn',a.shape,a.mean(),b.mean(),round(time.time()-t,1),flush=True)
for n,x in(('sebelum',a),('sesudah',b)):
    i=bpy.data.images.new(n,1024,1024);z=np.ones((1024,1024,4),'f4');z[...,:3]=np.clip(x*.9,0,1)**(1/2.2);i.pixels.foreach_set(z.ravel());i.filepath_raw=os.path.join(KERJA,'lm',n+'.png');i.file_format='PNG';i.save()
