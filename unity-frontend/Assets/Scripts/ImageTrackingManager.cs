using System.Collections.Generic;
using UnityEngine;
using UnityEngine.XR.ARFoundation;
using UnityEngine.XR.ARSubsystems;

[RequireComponent(typeof(ARTrackedImageManager))]
public class ImageTrackingManager : MonoBehaviour
{
    [SerializeField]
    private List<GameObject> prefabs = new List<GameObject>();

    private ARTrackedImageManager _trackedImageManager;

    private Dictionary<string, GameObject> _spawnedObjects = new Dictionary<string, GameObject>();
      
    public Dictionary<string, GameObject> GetActiveObjects()
    {
        Dictionary<string, GameObject> active = new Dictionary<string, GameObject>();

        foreach (var kv in _spawnedObjects)
        {
            if (kv.Value.activeInHierarchy)
            {
                active[kv.Key] = kv.Value;
            }
        }

        return active;
    }

    private HashSet<string> _placedImages = new HashSet<string>();

    private void Awake()
    {
        _trackedImageManager = GetComponent<ARTrackedImageManager>();
    }

    private void OnEnable()
    {
        _trackedImageManager.trackedImagesChanged += OnTrackedImagesChanged;
    }

    private void OnDisable()
    {
        _trackedImageManager.trackedImagesChanged -= OnTrackedImagesChanged;
    }

    private void Start()
    {
        foreach (GameObject prefab in prefabs)
        {
            GameObject obj = Instantiate(prefab, Vector3.zero, Quaternion.identity);

            obj.name = prefab.name; 
            obj.SetActive(false);

            _spawnedObjects[prefab.name] = obj;
        }
    }

    private void OnTrackedImagesChanged(ARTrackedImagesChangedEventArgs eventArgs)
    {
        foreach (var trackedImage in eventArgs.added)
        {
            UpdateOrPlaceObject(trackedImage);
        }

        foreach (var trackedImage in eventArgs.updated)
        {
            UpdateOrPlaceObject(trackedImage);
        }
    }

    private void UpdateOrPlaceObject(ARTrackedImage trackedImage)
    {
        string imageName = trackedImage.referenceImage.name;

        if (!_spawnedObjects.ContainsKey(imageName))
        {
            Debug.LogWarning($"No prefab mapped for: {imageName}");
            return;
        }

        GameObject obj = _spawnedObjects[imageName];

        if (!_placedImages.Contains(imageName))
        {
            obj.SetActive(true);
            _placedImages.Add(imageName);

            Debug.Log($"Spawned prefab for : {imageName}");
        }

        if (trackedImage.trackingState == TrackingState.Tracking)
        {
            obj.transform.position = trackedImage.transform.position;
            obj.transform.rotation = trackedImage.transform.rotation * Quaternion.Euler(0, 180f, 0);        }
    }
}