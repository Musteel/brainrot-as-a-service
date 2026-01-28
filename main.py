from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from dotenv import load_dotenv
import json
import random
import os
from google import genai
from pathlib import Path

load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")
if not gemini_key:
    raise RuntimeError("GEMINI_API_KEY is not set")

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Brainrot API",
    description="Return a random brainrot quote.",
    version="1.0.0"
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

def load_quotes():
    quotes_file = Path("quotes.json")
    if not quotes_file.exists():
        raise Exception("quotes.json not found")
    with open(quotes_file, "r") as f:
        return json.load(f)

quotes = load_quotes()["quotes"]

client = genai.Client(api_key=gemini_key)

@app.get("/", response_class=HTMLResponse)
def get_index(request: Request):
    return HTMLResponse(content="<h1>Brainrot API</h1>")

@app.get("/brainrot", response_class=JSONResponse)
@limiter.limit("10 per minute")
def get_quote(request: Request):
    quote = random.choice(quotes)
    return JSONResponse({
        "quote": quote
        })

@app.get("/ai-brainrot", response_class=JSONResponse)
@limiter.limit("10 per minute")
def generate_quote(request: Request):
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents="Generate a Gen-Z brainrot quote",
        )
        text = getattr(response, "text", None)
        if not text:
            raise ValueError("Empty response from GenAI")
        return {"quote": text}
    except Exception:
        return JSONResponse(status_code=502, content={"error": "AI provider error"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)
