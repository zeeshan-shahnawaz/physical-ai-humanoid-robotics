# RAG Chatbot Setup Guide

Complete guide to set up and deploy the RAG chatbot for the Physical AI & Humanoid Robotics textbook.

## Overview

The RAG chatbot uses:
- **FastAPI** - Backend API
- **OpenAI** - LLM and embeddings
- **Neon Postgres** - Database for chat history
- **Qdrant Cloud** - Vector database for semantic search
- **React** - Frontend chatbot component

## Step 1: Set Up Accounts

### 1.1 OpenAI Account
1. Go to https://platform.openai.com
2. Sign up or log in
3. Go to API Keys: https://platform.openai.com/api-keys
4. Create a new API key
5. Copy and save it (you'll need it later)

### 1.2 Neon Postgres Database
1. Go to https://neon.tech
2. Sign up for a free account
3. Create a new project
4. Copy the connection string (looks like: `postgresql://user:pass@host.neon.tech/dbname?sslmode=require`)
5. Save it for later

### 1.3 Qdrant Cloud
1. Go to https://cloud.qdrant.io
2. Sign up for free tier
3. Create a new cluster
4. Get your cluster URL and API key
5. Save them for later

## Step 2: Backend Setup

### 2.1 Install Python Dependencies

```bash
cd backend
pip install -r requirements.txt
```

Or use a virtual environment:

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2.2 Configure Environment Variables

Create a `.env` file in the `backend` directory:

```bash
cd backend
cp .env.example .env
```

Edit `.env` and fill in your credentials:

```env
# OpenAI
OPENAI_API_KEY=sk-your-openai-key-here

# Neon Postgres
DATABASE_URL=postgresql://user:pass@host.neon.tech/dbname?sslmode=require

# Qdrant
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-qdrant-api-key
QDRANT_COLLECTION_NAME=physical_ai_textbook

# FastAPI
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io

# Environment
ENVIRONMENT=development
```

### 2.3 Ingest Book Content

Run the ingestion script to add all book content to Qdrant:

```bash
cd backend
python scripts/ingest_content.py
```

This will:
- Read all markdown files from the `docs` directory
- Split them into chunks
- Generate embeddings using OpenAI
- Store them in Qdrant

**Note**: This may take a few minutes and will use OpenAI API credits.

### 2.4 Start the Backend Server

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

Test it: `http://localhost:8000/docs` (Swagger UI)

## Step 3: Frontend Integration

The chatbot component is already integrated into Docusaurus via `src/theme/Root.tsx`.

### 3.1 Configure API URL

For local development, the chatbot will use `http://localhost:8000` by default.

For production, you need to set the API URL. You can do this by:

**Option 1: Environment Variable**
Add to your deployment environment:
```
CHATBOT_API_URL=https://your-api-url.com
```

**Option 2: Window Variable**
Add to your `docusaurus.config.ts` or a custom script:

```typescript
// In a script tag or custom HTML
window.CHATBOT_API_URL = 'https://your-api-url.com';
```

### 3.2 Test Locally

1. Start Docusaurus dev server:
```bash
npm start
```

2. Start the backend:
```bash
cd backend
uvicorn app.main:app --reload
```

3. Open http://localhost:3000
4. Click the chatbot button (bottom right)
5. Try asking a question!

## Step 4: Deploy Backend

### 4.1 Deploy to Railway/Render/Fly.io

**Railway** (Recommended):
1. Go to https://railway.app
2. Create new project
3. Connect your GitHub repo
4. Add environment variables from `.env`
5. Deploy!

**Render**:
1. Go to https://render.com
2. Create new Web Service
3. Connect GitHub repo
4. Set build command: `pip install -r requirements.txt`
5. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Add environment variables
7. Deploy!

### 4.2 Update Frontend API URL

After deploying, update the frontend to use your production API URL.

## Step 5: Features

### 5.1 Text Selection

Users can:
1. Select text on any page
2. Ask questions about the selected text
3. The chatbot will use both the selected text and book content to answer

### 5.2 Conversation History

- Each session maintains conversation history
- Last 5 messages are used as context
- Sessions are stored in Neon Postgres

### 5.3 Source Citations

- Answers include source citations
- Shows which chapter/section the information came from

## Troubleshooting

### Backend won't start
- Check all environment variables are set
- Verify database connection string
- Check Qdrant credentials

### Chatbot not appearing
- Check browser console for errors
- Verify API URL is correct
- Ensure backend is running

### No answers / errors
- Check OpenAI API key is valid
- Verify content was ingested to Qdrant
- Check backend logs for errors

### CORS errors
- Add your frontend URL to `CORS_ORIGINS` in `.env`
- Restart backend after changing

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /api/chat/message` - Send chat message
- `POST /api/chat/session` - Create new session
- `GET /api/chat/session/{session_id}/messages` - Get session messages

## Next Steps

1. Customize the chatbot UI
2. Add more features (file upload, etc.)
3. Improve RAG retrieval
4. Add analytics
5. Optimize for production

## Support

For issues or questions, open an issue on GitHub or contact the Panaversity team.

