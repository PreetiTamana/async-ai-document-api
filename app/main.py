import asyncio

from fastapi import FastAPI
from pydantic import BaseModel

from app.llm import (
    summarize_text,
    extract_keywords,
    generate_title,
)


app = FastAPI()


class SummarizeRequest(BaseModel):
    text: str


class DocumentRequest(BaseModel):
    text: str


@app.get("/")
async def root():
    return {"message": "Async AI API is running"}


@app.post("/summarize")
async def summarize(request: SummarizeRequest):
    summary = await summarize_text(request.text)

    return {
        "summary": summary
    }


@app.post("/process")
async def process_document(request: DocumentRequest):
    summary, keywords, title = await asyncio.gather(
        summarize_text(request.text),
        extract_keywords(request.text),
        generate_title(request.text),
    )

    return {
        "title": title,
        "summary": summary,
        "keywords": keywords,
    }