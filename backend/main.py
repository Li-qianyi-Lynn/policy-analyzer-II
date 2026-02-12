# backend/main.py
from fastapi import FastAPI, UploadFile, File, Form
from typing import List
import anthropic
import fitz
from config import config 

app = FastAPI()
client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)

@app.post("/analyze")
async def analyze_policies(
    files: List[UploadFile] = File(...),
    prompt: str = Form(...)
):
    combined_text = ""
    for file in files:
        content = await file.read()
        doc = fitz.open(stream=content, filetype="pdf")
        combined_text += f"\n[Document: {file.filename}]\n"
        for page in doc:
            combined_text += page.get_text()

    response = client.messages.create(
        model=config.CLAUDE_MODEL,
        max_tokens=60000,  # 64000 上限
        messages=[{"role": "user", "content": f"Context:\n{combined_text}\n\nTask: {prompt}"}]
    )
    
    return {"analysis": response.content[0].text}