using System;
using System.IO;
using UnityEngine;

public static class WavUtility
{
    public static byte[] FromAudioClip(float[] samples, int channels, int sampleRate)
    {
        MemoryStream stream = new MemoryStream();

        int byteCount = samples.Length * 2;

        WriteString(stream, "RIFF");
        WriteInt(stream, 36 + byteCount);
        WriteString(stream, "WAVE");

        WriteString(stream, "fmt ");
        WriteInt(stream, 16);
        WriteShort(stream, 1);
        WriteShort(stream, (short)channels);
        WriteInt(stream, sampleRate);
        WriteInt(stream, sampleRate * channels * 2);
        WriteShort(stream, (short)(channels * 2));
        WriteShort(stream, 16);

        WriteString(stream, "data");
        WriteInt(stream, byteCount);

        foreach (var sample in samples)
        {
            short intData = (short)(sample * short.MaxValue);
            WriteShort(stream, intData);
        }

        return stream.ToArray();
    }

    static void WriteString(Stream stream, string value)
    {
        byte[] bytes = System.Text.Encoding.UTF8.GetBytes(value);
        stream.Write(bytes, 0, bytes.Length);
    }

    static void WriteInt(Stream stream, int value)
    {
        byte[] bytes = BitConverter.GetBytes(value);
        stream.Write(bytes, 0, bytes.Length);
    }

    static void WriteShort(Stream stream, short value)
    {
        byte[] bytes = BitConverter.GetBytes(value);
        stream.Write(bytes, 0, bytes.Length);
    }
}