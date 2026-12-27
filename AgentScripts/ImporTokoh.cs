using System.Linq;using UnityEditor;using UnityEngine;using RWB;
/// Mengimpor ulang model tokoh saja (dipakai setelah cara impornya berubah), lalu memeriksa bentuk wajahnya.
public static class ImporTokoh{
 public static string Jalan(){var f=System.IO.Directory.GetFiles("Assets/_RWB/Model","tokoh_*.rwb").Select(x=>x.Replace('\\','/')).ToArray();AssetDatabase.StartAssetEditing();try{foreach(var x in f)AssetDatabase.ImportAsset(x,ImportAssetOptions.ForceUpdate);}finally{AssetDatabase.StopAssetEditing();}return Cek();}
 public static string Cek()=>string.Join("\n",System.IO.Directory.GetFiles("Assets/_RWB/Model","tokoh_*.rwb").Select(x=>{var m=AssetDatabase.LoadAssetAtPath<GameObject>(x.Replace('\\','/')).GetComponent<Tokoh>().kepala.sharedMesh;return System.IO.Path.GetFileName(x)+" "+m.blendShapeCount+" lirik "+(m.GetBlendShapeIndex("LirikKanan")>=0);}));
}
