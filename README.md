# Async AI Document Processing API

An asynchronous AI-powered document processing API built using **FastAPI, Python, Ollama, and local LLMs**.

This project demonstrates asynchronous programming, concurrent LLM tasks, API development, request validation, and automated testing.

## 🚀 Features

- Generate document summaries using a local LLM.
- Extract important keywords from documents.
- Generate relevant document titles.
- Process multiple AI tasks concurrently using `asyncio.gather()`.
- Validate API requests using Pydantic.
- Handle errors and request timeouts.
- Test API endpoints using Pytest.

## 🛠️ Technologies Used

- Python
- FastAPI
- Ollama
- Llama 3.2 (3B)
- Pydantic
- Asyncio
- Pytest
- HTTPX

## 📁 Project Structure

```text
async-ai-document-api/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── llm.py
│
├── tests/
│   ├── __init__.py
│   └── test_api.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/async-ai-document-api.git
cd async-ai-document-api
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and start Ollama

Download Ollama from:

https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2:3b
```

Make sure the Ollama service is running before starting the API.

## ▶️ Run the API

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## 📌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/summarize` | Generate a document summary |
| POST | `/process` | Generate title, summary, and keywords |

### Example Request

**POST `/process`**

```json
{
  "text": "Artificial Intelligence is transforming software development through code generation, debugging, automation, and documentation."
}
```

### Example Response

```json
{
  "title": "AI in Software Development",
  "summary": "Artificial Intelligence is transforming software development by supporting code generation, debugging, automation, and documentation.",
  "keywords": [
    "Artificial Intelligence",
    "code generation",
    "debugging",
    "automation",
    "documentation"
  ],
  "process_time": 11.5
}
```

*The response content and processing time will vary depending on the input and local model performance.*

## ⚡ Asynchronous Processing

The `/process` endpoint uses Python's `asyncio.gather()` to execute three independent AI tasks concurrently:

- Text summarization
- Keyword extraction
- Title generation

This demonstrates concurrent asynchronous execution of LLM requests.

## 🧪 Run Tests

Run the automated test suite:

```bash
pytest -v
```

The tests cover API responses, request validation, and error handling.

## 🎯 Learning Objectives

This project explores:

- Building REST APIs using FastAPI.
- Working with asynchronous Python.
- Integrating local LLMs through Ollama.
- Running concurrent AI tasks.
- Validating requests and responses with Pydantic.
- Handling API errors and timeouts.
- Writing automated tests with Pytest.

## 🔮 Future Improvements

- Background document processing.
- File upload support for PDF and TXT documents.
- Job status tracking.
- Persistent storage for processed documents.
- Improved structured LLM responses.
- Performance monitoring and logging.

## 👨‍💻 Author

**PREETI TAMANA**

---

⭐ If you find this project interesting, feel free to star the repository!