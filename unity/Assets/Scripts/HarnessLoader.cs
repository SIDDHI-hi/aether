using UnityEngine;
using System.Runtime.InteropServices;
using System.Collections.Generic;

// Classes matching the Pydantic backend schema
[System.Serializable]
public class ComponentNode {
    public string id;
    public string type;
    public string label;
    public float[] position_2d; 
}

[System.Serializable]
public class NetlistData {
    public ComponentNode[] components;
    // Add Splices and Connections here as needed
}

public class HarnessLoader : MonoBehaviour
{
    public GameObject connectorPrefab;
    public GameObject splicePrefab;

    // This exposes a function to the browser's JavaScript
    [DllImport("__Internal")]
    private static extern void UnityReadySignal();

    void Start()
    {
        // Tell React the WebGL engine is ready to receive data
        #if UNITY_WEBGL && !UNITY_EDITOR
        UnityReadySignal();
        #endif
    }

    // This method is called from the WebGL index.html Javascript wrapper
    public void ReceiveNetlist(string jsonString)
    {
        Debug.Log("Received Netlist: " + jsonString);
        NetlistData netlist = JsonUtility.FromJson<NetlistData>(jsonString);
        SpawnComponents(netlist);
    }

    void SpawnComponents(NetlistData netlist)
    {
        foreach (var comp in netlist.components)
        {
            // Map 2D image coordinates to 3D world space.
            // Adjust the scaling factor (0.01f) based on your image size
            Vector3 spawnPos = new Vector3(
                comp.position_2d[0] * 0.01f - 4f, // Offset to center 
                0, 
                comp.position_2d[1] * -0.01f + 3f
            );

            GameObject prefabToUse = comp.type == "connector" ? connectorPrefab : splicePrefab;
            
            if (prefabToUse != null) {
                GameObject spawned = Instantiate(prefabToUse, spawnPos, Quaternion.identity);
                spawned.name = comp.id + "_" + comp.label;
                
                // Color coding
                Renderer rend = spawned.GetComponent<Renderer>();
                if (rend != null) {
                    rend.material.color = comp.type == "connector" ? Color.blue : new Color(1f, 0.5f, 0f); // Orange
                }
            }
        }
    }
}