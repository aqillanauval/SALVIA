using UnityEngine;using UnityEngine.UIElements;
namespace RWB{
/// Ikon garis yang digambar sendiri supaya arti tidak pernah bergantung pada warna saja.
public class Ikon:VisualElement{
 string jenis;Color warna;public Ikon(string j,Color w,float u=22){jenis=j;warna=w;style.width=u;style.height=u;style.flexShrink=0;style.marginRight=7;generateVisualContent+=Gambar;pickingMode=PickingMode.Ignore;}
 public static readonly Color Hijau=new(.31f,.77f,.54f),Teal=new(.56f,.90f,.85f),Oranye=new(.94f,.54f,.20f),Kuning=new(.94f,.71f,.16f),Redup=new(.73f,.80f,.88f),Gelap=new(.10f,.08f,.02f);
 void Gambar(MeshGenerationContext m){var p=m.painter2D;float s=contentRect.width/24f;Vector2 V(float x,float y)=>new(x*s,y*s);/* di atas kertas terang, warna ikon digelapkan supaya tetap terbaca */var warna=this.warna;var tk=resolvedStyle.color;if(tk.grayscale<.45f&&warna.grayscale>.42f){Color.RGBToHSV(warna,out var hh,out var ss,out var vv);warna=ss<.2f?tk:Color.HSVToRGB(hh,Mathf.Clamp01(ss*1.7f),Mathf.Min(vv,hh is>.05f and<.18f?.66f:.52f));}p.strokeColor=p.fillColor=warna;p.lineWidth=2.6f*s;p.lineCap=LineCap.Round;p.lineJoin=LineJoin.Round;
  void G(params float[] a){p.BeginPath();p.MoveTo(V(a[0],a[1]));for(int i=2;i<a.Length;i+=2)p.LineTo(V(a[i],a[i+1]));p.Stroke();}void B(float x,float y,float r,bool isi=false){p.BeginPath();p.Arc(V(x,y),r*s,0,360);if(isi)p.Fill();else p.Stroke();}
  void I(Color c,params float[] a){p.fillColor=c;p.BeginPath();p.MoveTo(V(a[0],a[1]));for(int i=2;i<a.Length;i+=2)p.LineTo(V(a[i],a[i+1]));p.ClosePath();p.Fill();p.fillColor=warna;}
  switch(jenis){
   case"cek":B(12,12,11,true);p.strokeColor=new(.05f,.17f,.11f);G(6.5f,12.5f,10.5f,16.5f,17.5f,8.5f);break;
   case"jalan":G(3,12,20,12);G(14,5.5f,20.5f,12,14,18.5f);break;
   case"henti":B(12,12,10);G(5.5f,5.5f,18.5f,18.5f);break;
   case"tunggu":B(12,12,10);G(12,6,12,12.5f,16.5f,15);break;
   case"tanya":B(12,12,10);p.BeginPath();p.Arc(V(12,9.5f),3.4f*s,180,400);p.Stroke();G(12.6f,12.7f,12,14.6f);B(12,18,1.2f,true);break;
   case"awas":I(warna,12,2,23,22,1,22);p.strokeColor=Gelap;G(12,9,12,15);p.fillColor=Gelap;B(12,18.6f,1.4f,true);break;
   case"air":I(warna,12,2,18.5f,13,17,18.5f,12,21,7,18.5f,5.5f,13);break;
   case"gelap":B(12,10,6);G(9.5f,19,14.5f,19);G(4,3,20,21);break;
   case"petir":I(warna,13.5f,1.5f,4.5f,13.5f,11,13.5f,9.5f,22.5f,19.5f,9.5f,13,9.5f);break;
   case"suara":I(warna,2,9,6.5f,9,12,4,12,20,6.5f,15,2,15);p.BeginPath();p.Arc(V(12,12),5*s,-45,45);p.Stroke();p.BeginPath();p.Arc(V(12,12),9.5f*s,-45,45);p.Stroke();break;
   case"lihat":p.BeginPath();p.MoveTo(V(1.5f,12));p.QuadraticCurveTo(V(12,1),V(22.5f,12));p.QuadraticCurveTo(V(12,23),V(1.5f,12));p.ClosePath();p.Stroke();B(12,12,3.4f,true);break;
   case"tulis":G(3,4,21,4,21,17,12,17,7,21.5f,7,17,3,17,3,4);G(7,8.5f,17,8.5f);G(7,12.5f,14,12.5f);break;
   case"roda":B(10,15.5f,6.5f);B(10,3.8f,1.8f,true);G(10,7,10.5f,12.5f,16,12.5f,19,18.5f);break;
   case"orang":B(12,6,4);p.BeginPath();p.MoveTo(V(4,22));p.QuadraticCurveTo(V(5,13),V(12,13));p.QuadraticCurveTo(V(19,13),V(20,22));p.Stroke();break;
   case"alat":G(5,19,14,10);B(16.5f,7.5f,4.5f);break;
   case"ukur":G(3,17,21,17,21,8,3,8,3,17);G(7.5f,8,7.5f,12);G(12,8,12,13);G(16.5f,8,16.5f,12);break;
   case"undakan":G(2,20,9,20,9,14,15,14,15,8,22,8);break;
   case"lebar":G(3,4,3,20);G(21,4,21,20);G(6.5f,12,17.5f,12);G(9.5f,9,6.5f,12,9.5f,15);G(14.5f,9,17.5f,12,14.5f,15);break;
   case"panah":I(warna,12,1,21,22,12,17,3,22);break;
   case"bendera":G(5,22,5,2.5f);I(warna,6,3,13,4.6f,21,2.4f,18,8.4f,21.5f,14,13,15.4f,6,13.6f);break;
   case"bintang":I(warna,12,1.5f,15,8.6f,22.5f,9.2f,16.8f,14.2f,18.5f,21.6f,12,17.7f,5.5f,21.6f,7.2f,14.2f,1.5f,9.2f,9,8.6f);break;
   case"buku":G(12,6,3,4,3,18.5f,12,21,21,18.5f,21,4,12,6,12,21);G(6,8.6f,9.4f,9.4f);G(14.6f,9.4f,18,8.6f);break;
   case"ulang":p.BeginPath();p.Arc(V(12,12.4f),8.4f*s,-40,250);p.Stroke();I(warna,5.4f,1.6f,14.4f,3.6f,8,10);break;
   case"putar":B(12,12,10.4f);I(warna,9.4f,7,17.4f,12,9.4f,17);break;
   case"gerigi":for(int i=0;i<8;i++){float r=i*Mathf.PI/4;p.lineWidth=4.4f*s;p.BeginPath();p.MoveTo(V(12+Mathf.Cos(r)*7,12+Mathf.Sin(r)*7));p.LineTo(V(12+Mathf.Cos(r)*9.4f,12+Mathf.Sin(r)*9.4f));p.Stroke();}p.lineWidth=3.6f*s;B(12,12,5.6f);break;
   case"keluar":G(12,3,4,3,4,21,12,21);G(9,12,21,12);G(16,6.8f,21.2f,12,16,17.2f);break;
   default:B(12,12,5,true);break;}}
}}
