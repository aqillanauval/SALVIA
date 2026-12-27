using UnityEditor;using UnityEngine;using UnityEngine.Rendering;using UnityEngine.Rendering.Universal;
/// Dipakai skrip penyusun scene di AgentScripts.
public static class AlatAdegan{
 /// Pantulan langit untuk kaca dan logam: langit dipotret sekali ke cubemap, jadi tidak perlu bake.
 public static void Pantulan(UnityEngine.Camera c,string n,bool isi=false){var cb=new Cubemap(128,UnityEngine.Experimental.Rendering.DefaultFormat.HDR,UnityEngine.Experimental.Rendering.TextureCreationFlags.MipChain);var a=c.GetUniversalAdditionalCameraData();int m=c.cullingMask;a.renderPostProcessing=false;if(!isi)c.cullingMask=0;c.RenderToCubemap(cb);c.cullingMask=m;a.renderPostProcessing=true;cb.Apply(true);cb.SmoothEdges(2);var j="Assets/_RWB/Data/Pantulan"+n+".asset";AssetDatabase.DeleteAsset(j);AssetDatabase.CreateAsset(cb,j);RenderSettings.defaultReflectionMode=DefaultReflectionMode.Custom;RenderSettings.customReflectionTexture=cb;RenderSettings.reflectionIntensity=1;}
}
