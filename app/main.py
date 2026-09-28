from fastapi import FastAPI
from pydantic import BaseModel
from app.llm import summarize_text

app = FastAPI()

class SummarizeRequest(BaseModel):
    text: str

@app.get("/")
async def root():
    return {"message": "Async AI API is running"}

@app.post("/summarize")
async def summarize(request: SummarizeRequest):

    summary = summarize_text(request.text)

    return {
        "summary": summary
    }