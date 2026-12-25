
import logging
import asyncio

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

import time

from app.llm import (
    summarize_text,
    extract_keywords,
    generate_title,
)

app = FastAPI()

logger = logging.getLogger(__name__)

class SummarizeResponse(BaseModel):
    summary: str
# Request models
class SummarizeRequest(BaseModel):
    text: str = Field(min_length=1)


class DocumentRequest(BaseModel):
    text: str = Field(min_length=1)


# Response model
class ProcessResponse(BaseModel):
    title: str
    summary: str
    keywords: list[str]
    process_time: float


@app.get("/")
async def root():
    return {"message": "Async AI API is running"}



@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(request: SummarizeRequest):
    try:
        summary = await asyncio.wait_for(
            summarize_text(request.text),
            timeout=60
        )

        return {"summary": summary}

    except asyncio.TimeoutError:
        raise HTTPException(
            status_code=504,
            detail="AI summarization timed out"
        )

    except Exception:
        logger.exception("Summarization failed")
        raise HTTPException(
            status_code=502,
            detail="AI summarization failed"
        )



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
