from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import json
import random
from pathlib import Path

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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, port=8000)
