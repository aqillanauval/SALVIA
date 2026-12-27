using System.IO;using System.Linq;using UnityEditor;using UnityEngine;using UnityEngine.Rendering.Universal;using RWB;
public static class Peta{
 /// Peta kampus dari atas: dipakai sebagai gambar peta di permainan. arg: tengahX,tengahZ,setengahSisi,ukuran,berkas
 public static string Potret(string arg){var f=arg.Split(',');float P(int i)=>float.Parse(f[i],System.Globalization.CultureInfo.InvariantCulture);int n=(int)P(3);
  var g=new GameObject("kam peta"){hideFlags=HideFlags.HideAndDontSave};var c=g.AddComponent<UnityEngine.Camera>();var a=c.GetUniversalAdditionalCameraData();a.renderPostProcessing=false;a.renderShadows=true;c.orthographic=true;c.orthographicSize=P(2);c.transform.position=new Vector3(P(0),220,P(1));c.transform.rotation=Quaternion.Euler(90,0,0);c.nearClipPlane=1;c.farClipPlane=260;c.clearFlags=CameraClearFlags.SolidColor;c.backgroundColor=new Color(.6f,.7f,.5f);
  bool kabut=RenderSettings.fog;RenderSettings.fog=false;var u=UnityEngine.Camera.main;var lama=u.transform.position;u.transform.position=new Vector3(P(0),60,P(1));foreach(var p in Object.FindObjectsByType<PenyebarSalinan>(FindObjectsSortMode.None)){p.mutu=3;p.LateUpdate();}
  var rt=new RenderTexture(n,n,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.sRGB);c.targetTexture=rt;c.Render();RenderTexture.active=rt;var t=new Texture2D(n,n,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,n,n),0,0);File.WriteAllBytes(f[4],f[4].EndsWith("jpg")?t.EncodeToJPG(88):t.EncodeToPNG());
  RenderTexture.active=null;foreach(var p in Object.FindObjectsByType<PenyebarSalinan>(FindObjectsSortMode.None))p.mutu=1;u.transform.position=lama;RenderSettings.fog=kabut;Object.DestroyImmediate(g);rt.Release();return f[4];}
}
