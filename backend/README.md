# RAG Chatbot Backend

FastAPI backend for the Physical AI & Humanoid Robotics textbook RAG chatbot.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and fill in your credentials:

```bash
cp .env.example .env
```

Required environment variables:
- `OPENAI_API_KEY`: Your OpenAI API key
- `DATABASE_URL`: Neon Postgres connection string
- `QDRANT_URL`: Qdrant Cloud cluster URL
- `QDRANT_API_KEY`: Qdrant API key

### 3. Set Up Database

The database tables will be created automatically on first run.

### 4. Ingest Book Content

Run the ingestion script to add book content to Qdrant:

```bash
python scripts/ingest_content.py
```

### 5. Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## API Endpoints

- `GET /`: Root endpoint
- `GET /health`: Health check
- `POST /api/chat/message`: Send chat message
- `POST /api/chat/session`: Create new session
- `GET /api/chat/session/{session_id}/messages`: Get session messages

## Development

The server runs on `http://localhost:8000` by default.

API documentation available at `http://localhost:8000/docs`.

