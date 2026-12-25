using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

public static class CampusPrint
{
    // Explicit recovery command only. Builds must never create, save or replace a scene.
    [MenuItem("Foldbook/Recovery/Bind missing visiting campuses")]
    public static void OpenNewSheets()
    {
        var current = SceneManager.GetActiveScene();
        if (Application.isBatchMode && current.isLoaded && !current.isDirty &&
            string.IsNullOrEmpty(current.path) && SceneManager.sceneCount == 1)
            EditorSceneManager.OpenScene(Bind.CampusPath,OpenSceneMode.Single);
        var list = new List<EditorBuildSettingsScene>(EditorBuildSettings.scenes);
        foreach (var campus in CampusDoor.Scenes.Skip(1))
        {
            string path = "Assets/Scenes/"+campus+".unity";
            if (!File.Exists(path) && !AssetDatabase.LoadAssetAtPath<SceneAsset>(path)) Make(campus,path);
            int at = list.FindIndex(item => item.path == path);
            if (at < 0) list.Add(new EditorBuildSettingsScene(path,true));
            else list[at].enabled = true;
        }
        EditorBuildSettings.scenes = list.ToArray();
    }

    static void Make(string campus, string path)
    {
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Additive);
        try
        {
            var root = new GameObject(campus+" • Lantern walk");
            SceneManager.MoveGameObjectToScene(root,scene);
            var visit = root.AddComponent<CampusVisit>();
            GameObject Child(string label)
            {
                var node = new GameObject(label);
                node.transform.SetParent(root.transform,false);
                return node;
            }
            visit.eye = Child("Reader").AddComponent<Camera>();
            visit.eye.tag = "MainCamera";
            visit.eye.gameObject.AddComponent<AudioListener>();
            visit.eye.transform.position = new Vector3(0,12,-34);
            visit.eye.transform.rotation = Quaternion.Euler(28,0,0);
            visit.sun = Child("Window light").AddComponent<Light>();
            visit.sun.type = LightType.Directional;
            visit.sun.shadows = LightShadows.Soft;
            visit.sun.transform.rotation = Quaternion.Euler(47,-38,0);
            PaperModel BindModel(string name)
            {
                string file = "Assets/Studio/Prefabs/"+campus+name+".prefab";
                var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(file);
                if (!prefab) throw new FileNotFoundException("Reimport the editable campus model",file);
                var instance = (GameObject)PrefabUtility.InstantiatePrefab(prefab,scene);
                return instance.GetComponent<PaperModel>();
            }
            visit.gardens = BindModel("Gardens");
            visit.halls = BindModel("Halls");
            visit.ink=AssetDatabase.LoadAssetAtPath<Texture2D>($"Assets/Campuses/Prints/{campus}Ink.png");
            visit.seals=AssetDatabase.LoadAssetAtPath<Texture2D>($"Assets/Campuses/Prints/{campus}Seals.png");
            if (!visit.ink || !visit.seals || !visit.gardens || !visit.halls || !EditorSceneManager.SaveScene(scene,path))
                throw new IOException("Could not bind "+path);
            Debug.Log("CAMPUS added "+path);
        }
        finally
        {
            EditorSceneManager.CloseScene(scene,true);
        }
    }
}
