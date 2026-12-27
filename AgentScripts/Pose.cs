using System.Collections.Generic;using System.Linq;using UnityEngine;using RWB;
/// Memotret tokoh pada pose ekstrem tanpa mode Play, untuk memeriksa sambungan bahu, siku, pinggul, dan baju.
/// "nama|lebar|id,id|pose,pose|sudut" : satu baris tiap tokoh, satu kolom tiap pose; sudut 0 = dari depan, 90 = samping.
public static class Pose{
 static readonly Dictionary<string,(int,Vector3)[]> P=new(){["diam"]=new (int,Vector3)[0],
  ["angkat"]=new[]{(5,new Vector3(-146,0,-17)),(6,new Vector3(-48,0,0)),(8,new Vector3(-146,0,17)),(9,new Vector3(-48,0,0))},["samping"]=new[]{(5,new Vector3(0,0,-85)),(8,new Vector3(0,0,85)),(6,Vector3.zero),(9,Vector3.zero)},
  ["lambai"]=new[]{(8,new Vector3(-136,0,26)),(9,new Vector3(-34,0,15))},["depan"]=new[]{(5,new Vector3(-90,0,0)),(8,new Vector3(-90,0,0)),(6,Vector3.zero),(9,Vector3.zero)},["siku"]=new[]{(5,new Vector3(-30,0,-8)),(6,new Vector3(-115,0,0)),(8,new Vector3(-30,0,8)),(9,new Vector3(-115,0,0))},
  ["belakang"]=new[]{(5,new Vector3(40,0,-10)),(8,new Vector3(40,0,10))},["duduk"]=new[]{(11,new Vector3(-88,0,0)),(12,new Vector3(88,0,0)),(14,new Vector3(-88,0,0)),(15,new Vector3(88,0,0))},["langkah"]=new[]{(11,new Vector3(-35,0,0)),(14,new Vector3(30,0,0)),(15,new Vector3(40,0,0))},["tunduk"]=new[]{(2,new Vector3(22,0,0)),(3,new Vector3(14,0,0)),(4,new Vector3(30,0,0))}};
 public static string Potret(string a){var q=a.Split('|');int w=int.Parse(q[1]),h=w*5/4;var I=q[2].Split(',');var L=q[3].Split(',');float sd=q.Length>4?float.Parse(q[4],System.Globalization.CultureInfo.InvariantCulture):20;var O=new Vector3(0,600,0);
  var g=new GameObject("pose"){hideFlags=HideFlags.HideAndDontSave};var k=new GameObject("kamera"){hideFlags=HideFlags.HideAndDontSave}.AddComponent<Camera>();k.fieldOfView=26;k.clearFlags=CameraClearFlags.SolidColor;k.backgroundColor=new Color(.62f,.68f,.72f);k.nearClipPlane=.05f;k.farClipPlane=30;
  var lm=new GameObject("lampu"){hideFlags=HideFlags.HideAndDontSave}.AddComponent<Light>();lm.type=LightType.Directional;lm.intensity=1.1f;lm.transform.rotation=Quaternion.Euler(35,200,0);
  var rt=new RenderTexture(w,h,24);rt.antiAliasing=4;var t=new Texture2D(w*L.Length,h*I.Length,TextureFormat.RGB24,false);k.targetTexture=rt;
  try{for(int b=0;b<I.Length;b++){var m=Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/_RWB/Model/tokoh_"+I[b]+".rwb"),O,Quaternion.identity,g.transform);foreach(var lod in m.GetComponentsInChildren<LODGroup>())lod.ForceLOD(0);var tk=m.GetComponent<Tokoh>();
    foreach(var r in m.GetComponentsInChildren<SkinnedMeshRenderer>(true)){r.updateWhenOffscreen=true;r.forceMatrixRecalculationPerRender=true;}
    for(int c=0;c<L.Length;c++){for(int i=0;i<tk.tulang.Length;i++)tk.tulang[i].localRotation=tk.data.kursi&&i>10?tk.data.pose[0].Q(i):Quaternion.identity;foreach(var(i,e)in P[L[c]])tk.tulang[i].localRotation=Quaternion.Euler(e);
     float s=(tk.data.tinggi>0?tk.data.tinggi:1);bool kaki=L[c]is"duduk"or"langkah"or"diam";var p=O+Vector3.up*(kaki?.92f:1.22f)*s;k.transform.position=p+Quaternion.Euler(0,sd,0)*Vector3.forward*(kaki?4.6f:3.2f);k.transform.LookAt(p);k.Render();RenderTexture.active=rt;t.ReadPixels(new Rect(0,0,w,h),c*w,(I.Length-1-b)*h);RenderTexture.active=null;}
    Object.DestroyImmediate(m);}
   t.Apply();System.IO.File.WriteAllBytes("Screenshots/"+q[0]+".jpg",t.EncodeToJPG(90));return "ok "+t.width+"x"+t.height;}
  finally{k.targetTexture=null;Object.DestroyImmediate(g);Object.DestroyImmediate(k.gameObject);Object.DestroyImmediate(lm.gameObject);Object.DestroyImmediate(rt);Object.DestroyImmediate(t);}}
}
