# Brainrot API 

A FastAPI service that serves Gen-Z brainrot quotes - both from a curated collection and AI-generated using Google Gemini.

## Features

-  **Static Quotes**: Get random brainrot quotes from a curated collection
-  **AI-Generated**: Dynamic brainrot quotes powered by Google Gemini
-  **Rate Limited**: Built-in rate limiting to prevent abuse
-  **Fast & Lightweight**: Built with FastAPI for high performance

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

> Get your free Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)

### 3. Run the Server

```bash
python main.py
```

The API will be available at `http://127.0.0.1:8000`

## API Endpoints

### `GET /`
Returns a simple HTML homepage.

**Example:**
```bash
curl http://127.0.0.1:8000/
```

---

### `GET /brainrot`
Returns a random quote from the static collection.

**Rate Limit:** 10 requests per minute

**Response:**
```json
{
  "quote": "Live, Laugh, Lobotomy"
}
```

**Example:**
```bash
curl http://127.0.0.1:8000/brainrot
```

---

### `GET /ai-brainrot`
Generates a fresh brainrot quote using Google Gemini AI.

**Rate Limit:** 10 requests per minute

**Response:**
```json
{
  "quote": "POV: you thought adulting would be easier but now you're Googling 'is cereal a soup'"
}
```

**Example:**
```bash
curl http://127.0.0.1:8000/ai-brainrot
```

## Project Structure

```text
brainrot-as-a-service/
├── main.py           # FastAPI application
├── quotes.json       # Static quote collection (100+ quotes)
├── requirements.txt  # Python dependencies
├── .env             # Environment variables (not in repo)
└── README.md        # This file
```

## Tech Stack

- **FastAPI** - Modern web framework
- **Google Gemini** - AI quote generation
- **SlowAPI** - Rate limiting
- **Uvicorn** - ASGI server

## License

Open source - feel free to use and modify!