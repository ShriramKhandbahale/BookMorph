using System.Collections;
using UnityEngine;
using UnityEngine.Networking;

[System.Serializable]
public class ChatResponse
{
    public string agent;
    public string question;
    public string answer;
    public string audio_url;
}

public class InteractionManager : MonoBehaviour
{
    public string apiUrl = "http://127.0.0.1:8000/chat";
    public MicInputManager micInput;
    public AgentSelector agentSelector;
    public AudioPlaybackManager audioPlayback;

    void Start()
    {
        if (micInput != null)
        {
            micInput.OnRecordingComplete += OnVoiceCaptured;
        }
        else
        {
            Debug.LogError("MicInputManager not assigned");
        }
    }

    void OnVoiceCaptured(byte[] wav)
    {
        Debug.Log("Voice captured successfully");
        StartCoroutine(Process(wav));
    }

    IEnumerator Process(byte[] wav)
    {
        GameObject selectedObject;
        string agent = agentSelector.GetBestAgent(out selectedObject);

        if (agent == null || selectedObject == null)
        {
            Debug.LogWarning("No agent selected");
            yield break;
        }

        Debug.Log("Selected agent: " + agent);

        WWWForm form = new WWWForm();
        form.AddBinaryData("file", wav, "audio.wav", "audio/wav");
        form.AddField("agent", agent);

        UnityWebRequest request = UnityWebRequest.Post(apiUrl, form);
        request.timeout = 600;

        yield return request.SendWebRequest();

        if (request.result != UnityWebRequest.Result.Success)
        {
            Debug.LogError("API Error: " + request.error);
            yield break;
        }

        Debug.Log("API Response 200");

        ChatResponse res = JsonUtility.FromJson<ChatResponse>(request.downloadHandler.text);

        if (audioPlayback != null)
        {
            audioPlayback.Play(res.audio_url, selectedObject);
        }
        else
        {
            Debug.LogError("AudioPlaybackManager not assigned");
        }
    }
}