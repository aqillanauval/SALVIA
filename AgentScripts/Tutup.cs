using UnityEditor;using UnityEditor.SceneManagement;
/// Menutup Editor bila tidak ada scene yang belum tersimpan.
public static class Tutup{public static string J(){for(int i=0;i<EditorSceneManager.sceneCount;i++)if(EditorSceneManager.GetSceneAt(i).isDirty)return "ada scene belum tersimpan: "+EditorSceneManager.GetSceneAt(i).name;AssetDatabase.SaveAssets();EditorApplication.delayCall+=()=>EditorApplication.Exit(0);return "menutup";}}
