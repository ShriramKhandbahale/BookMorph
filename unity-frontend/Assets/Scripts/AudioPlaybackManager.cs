using System.Collections;
using UnityEngine;
using UnityEngine.Networking;
using uLipSync;

public class AudioPlaybackManager : MonoBehaviour
{
    public void Play(string url, GameObject targetObject)
    {
        StartCoroutine(PlayCoroutine(url, targetObject));
    }

    private IEnumerator PlayCoroutine(string url, GameObject targetObject)
    {
        Debug.Log("Fetching audio: " + url);

        if (string.IsNullOrEmpty(url))
        {
            Debug.LogError("Audio field missing");
            yield break;
        }

        using var req = UnityWebRequestMultimedia.GetAudioClip(url, AudioType.WAV);
        yield return req.SendWebRequest();

        if (req.result != UnityWebRequest.Result.Success)
        {
            Debug.LogError("Audio load failed: " + req.error);
            yield break;
        }

        var clip = DownloadHandlerAudioClip.GetContent(req);

        if (clip == null)
        {
            Debug.LogError("Audio clip null");
            yield break;
        }

        Debug.Log("Audio loaded. length: " + clip.length);

        var source = targetObject.GetComponentInChildren<AudioSource>();

        if (source == null)
        {
            Debug.LogError("Missing AudioSource");
            yield break;
        }

        source.Stop();
        source.clip = clip;
        source.loop = false;
        source.playOnAwake = false;
        source.spatialBlend = 0f;
        source.volume = 1f;
        source.mute = false;

        yield return null;

        source.Play();

        yield return new WaitForSeconds(0.5f);
    }
}