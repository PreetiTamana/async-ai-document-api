
import asyncio
import time

from fastapi import FastAPI
from pydantic import BaseModel

from app.llm import (
    summarize_text,
    extract_keywords,
    generate_title,
)

app = FastAPI()


# Request models
class SummarizeRequest(BaseModel):
    text: str


class DocumentRequest(BaseModel):
    text: str


# Response model
class ProcessResponse(BaseModel):
    title: str
    summary: str
    keywords: list[str]
    process_time: float


@app.get("/")
async def root():
    return {"message": "Async AI API is running"}


@app.post("/summarize")
async def summarize(request: SummarizeRequest):
    summary = await summarize_text(request.text)

    return {
        "summary": summary
    }


@app.post("/process", response_model=ProcessResponse)
async def process_document(request: DocumentRequest):
    start = time.perf_counter()

    summary, keywords, title = await asyncio.gather(
        summarize_text(request.text),
        extract_keywords(request.text),
        generate_title(request.text),
    )

    end = time.perf_counter()
    process_time = end - start

    print(f"Process time: {process_time:.2f} seconds")

    return {
        "title": title,
        "summary": summary,
        "keywords": keywords,
        "process_time": round(process_time, 2)
    }
