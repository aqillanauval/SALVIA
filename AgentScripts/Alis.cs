using System.Linq;using UnityEngine;using UnityEditor;
/// Mengimpor ulang satu model lalu menyebut bentuk wajahnya.
public static class Alis{public static string Impor(string n){var p="Assets/_RWB/Model/"+n+".rwb";AssetDatabase.ImportAsset(p,ImportAssetOptions.ForceUpdate);var k=AssetDatabase.LoadAssetAtPath<GameObject>(p).GetComponentsInChildren<SkinnedMeshRenderer>().FirstOrDefault(r=>r.name=="kepala");return k?string.Join(",",Enumerable.Range(0,k.sharedMesh.blendShapeCount).Select(k.sharedMesh.GetBlendShapeName)):"tanpa kepala";}}
