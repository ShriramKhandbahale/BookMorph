using UnityEngine;

public class AgentSelector : MonoBehaviour
{
    public ImageTrackingManager trackingManager;
    public Camera arCamera;

    public string GetBestAgent(out GameObject selectedObject)
    {
        selectedObject = null;

        if (trackingManager == null || arCamera == null)
        {
            Debug.LogError("Missing references in AgentSelector");
            return null;
        }

        var activeObjects = trackingManager.GetActiveObjects();

        if (activeObjects.Count == 0)
            return null;

        float bestScore = float.MaxValue;
        string bestAgent = null;

        foreach (var kv in activeObjects)
        {
            GameObject obj = kv.Value;

            Vector3 vp = arCamera.WorldToViewportPoint(obj.transform.position);

            if (vp.z < 0) continue;
            if (vp.x < 0 || vp.x > 1 || vp.y < 0 || vp.y > 1) continue;

            Vector2 center = new Vector2(0.5f, 0.5f);
            Vector2 objPos = new Vector2(vp.x, vp.y);

            float score = Vector2.Distance(center, objPos);

            if (score < bestScore)
            {
                bestScore = score;
                bestAgent = kv.Key;
                selectedObject = obj;
            }
        }

        return bestAgent;
    }
}