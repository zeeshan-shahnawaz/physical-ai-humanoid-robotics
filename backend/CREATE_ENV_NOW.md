# ⚠️ URGENT: Create .env File Now!

The .env file is missing! Here's how to create it:

## Quick Method: PowerShell

Open PowerShell and run:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend
notepad .env
```

Then paste this and fill in your keys:

```env
GROK_API_KEY=your_grok_key_here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

OPENAI_API_KEY=your_openai_key_here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

DATABASE_URL=your_neon_connection_string_here
QDRANT_URL=your_qdrant_url_here
QDRANT_API_KEY=your_qdrant_key_here
QDRANT_COLLECTION_NAME=physical_ai_textbook

API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io
ENVIRONMENT=development
```

**Important:**
1. Replace ALL `your_..._here` with your actual keys
2. Save the file
3. Make sure it's named `.env` (not `.env.txt`)

## Verify File Exists

After creating, verify:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend
dir .env
```

You should see `.env` in the list!

## Then Try Again

After creating .env file, run:

```powershell
python scripts/ingest_content.py
```

