using System.Linq;using UnityEditor;using UnityEditor.Build.Reporting;
/// Bangun.Jadi "uji|rilis" → Build/Uji/RWB.exe (development, menerima -uji) atau Build/SALVIA-<versi>/SALVIA.exe, terpisah per versi supaya game yang sedang dibuka tidak tertimpa
public static class Bangun{public static string Jadi(string a){bool u=a=="uji";
 var r=BuildPipeline.BuildPlayer(new BuildPlayerOptions{scenes=EditorBuildSettings.scenes.Where(s=>s.enabled).Select(s=>s.path).ToArray(),target=BuildTarget.StandaloneWindows64,locationPathName=u?"Build/Uji/RWB.exe":$"Build/SALVIA-{PlayerSettings.bundleVersion}/SALVIA.exe",options=u?BuildOptions.Development:BuildOptions.CompressWithLz4HC});
 var s=r.summary;return $"{s.result}: {s.totalErrors} galat, {s.totalWarnings} peringatan, {s.totalSize/1048576} MB, {s.totalTime.TotalSeconds:0} dtk "+string.Join(" | ",r.steps.SelectMany(x=>x.messages).Where(m=>m.type==UnityEngine.LogType.Error||m.type==UnityEngine.LogType.Exception).Select(m=>m.content).Take(5));}}
