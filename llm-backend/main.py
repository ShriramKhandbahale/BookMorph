from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
import uuid
import os

from graph.build_graph import build_graph
from tts.qwen_tts import generate_audio
from stt.whisper_stt import transcribe 
4 
app = FastAPI()
graph = build_graph()

app.mount("/audio", StaticFiles(directory="audio"), name="audio")


@app.post("/chat")
async def chat(
    request: Request,
    file: UploadFile = File(...),
    agent: str = Form(...)
):
    temp_filename = f"temp_{uuid.uuid4()}.wav"

    with open(temp_filename, "wb") as f:
        f.write(await file.read())

    user_text = transcribe(temp_filename)

    os.remove(temp_filename)

    print("USER:", user_text)

    result = graph.invoke({
        "agent_name": agent,
        "user_input": user_text,
    })

    answer = result["response"]

    audio_path = generate_audio(answer, agent)
    filename = audio_path.split("/")[-1]

    return {
        "agent": agent,
        "question": user_text,
        "answer": answer,
        "audio_url": f"{str(request.base_url).rstrip('/')}/audio/{filename}"
    }