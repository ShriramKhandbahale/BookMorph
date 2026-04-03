using System;
using UnityEngine;

public class MicInputManager : MonoBehaviour
{
    public int sampleRate = 16000;
    public float silenceThreshold = 0.015f;
    public float silenceDuration = 1.2f;

    public event Action<byte[]> OnRecordingComplete;

    private AudioClip micClip;
    private string micDevice;

    private bool isRecording = false;
    private float silenceTimer = 0f;
    private bool hasSpoken = false;

    private void Start()
    {
        if (Microphone.devices.Length == 0)
        {
            Debug.LogError("No mic detected");
            return;
        }

        micDevice = Microphone.devices[0];

        StartRecording();
    }

    private void Update()
    {
        if (!isRecording) return;

        float level = GetMicLevel();

        if (level > silenceThreshold)
        {
            hasSpoken = true;
            silenceTimer = 0f;
        }
        else
        {
            silenceTimer += Time.deltaTime;
        }

        if (hasSpoken && silenceTimer > silenceDuration)
        {
            StopRecording();
        }
    }

    void StartRecording()
    {
        if (isRecording) return;

        micClip = Microphone.Start(micDevice, true, 10, sampleRate);
        isRecording = true;

        silenceTimer = 0f;
        hasSpoken = false;

        Debug.Log("Recording started");
    }

    void StopRecording()
    {
        int position = Microphone.GetPosition(micDevice);
        Microphone.End(micDevice);

        isRecording = false;

        if (position <= 0 || micClip == null)
        {
            Debug.LogWarning("Empty recording");
            StartRecording();
            return;
        }

        float[] samples = new float[position * micClip.channels];
        micClip.GetData(samples, 0);

        byte[] wavData = WavUtility.FromAudioClip(samples, micClip.channels, sampleRate);

        Debug.Log("Voice capture successful");

        OnRecordingComplete?.Invoke(wavData);

        StartRecording();
    }

    float GetMicLevel()
    {
        if (micClip == null) return 0f;

        int micPosition = Microphone.GetPosition(micDevice) - 128;
        if (micPosition < 0) return 0;

        float[] waveData = new float[128];
        micClip.GetData(waveData, micPosition);

        float level = 0f;

        foreach (var sample in waveData)
        {
            level += Mathf.Abs(sample);
        }

        return level / 128f;
    }
}