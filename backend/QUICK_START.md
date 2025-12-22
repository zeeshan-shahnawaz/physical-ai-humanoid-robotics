# Quick Start - Get Running in 10 Minutes!

## ✅ What You Need:

1. ✅ Grok API key (you have it!)
2. OpenAI API key ($5 free - get it now!)
3. Neon database (free - 2 minutes)
4. Qdrant (free - 2 minutes)

---

## 🚀 Super Quick Setup:

### 1. Get OpenAI Free Key (2 min)
- Go to: https://platform.openai.com/api-keys
- Create key → Copy it
- **$5 free credit included!**

### 2. Get Neon Database (2 min)
- Go to: https://neon.tech
- Sign up → Create project → Copy connection string

### 3. Get Qdrant (2 min)
- Go to: https://cloud.qdrant.io
- Sign up → Create cluster → Copy URL + API key

### 4. Create .env File (2 min)
In `backend` folder, create `.env`:

```env
GROK_API_KEY=your-grok-key
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

OPENAI_API_KEY=sk-your-openai-key
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

DATABASE_URL=your-neon-connection-string
QDRANT_URL=your-qdrant-url
QDRANT_API_KEY=your-qdrant-key
QDRANT_COLLECTION_NAME=physical_ai_textbook

API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io
ENVIRONMENT=development
```

### 5. Install & Run (2 min)
```powershell
cd backend
pip install -r requirements.txt
python scripts/ingest_content.py
uvicorn app.main:app --reload
```

### 6. Start Frontend (1 min)
New PowerShell:
```powershell
npm start
```

### 7. Test! (1 min)
- Open http://localhost:3000
- Click chatbot button (bottom right)
- Ask: "What is Physical AI?"

**Done! 🎉**

---

## 💰 Cost: ~$0
- Grok: Your key ✅
- OpenAI: $5 free credit ✅
- Everything else: FREE ✅

**You're all set!** 🚀

