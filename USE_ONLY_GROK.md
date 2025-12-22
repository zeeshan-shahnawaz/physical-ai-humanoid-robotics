# Use Only Grok API - Complete Setup Guide

## ✅ Yes! You can use just Grok API for everything!

**Setup:**
- **Grok API** → For chat completions (answering questions)
- **Free Local Embeddings** → For document search (completely free, no API needed!)

This means you **ONLY need Grok API key** - everything else is free! 🎉

---

## 🚀 Step-by-Step Setup

### Step 1: Update your `.env` file

Open `backend/.env` and set:

```env
# Grok API (REQUIRED - for chat)
GROK_API_KEY=xai-your-grok-api-key-here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

# Disable free chat (use Grok instead)
USE_FREE_CHAT=false

# Use FREE local embeddings (no OpenAI needed!)
USE_FREE_EMBEDDINGS=true

# OpenAI (OPTIONAL - leave empty if using free embeddings)
OPENAI_API_KEY=
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# Database (you already have these)
DATABASE_URL=your_neon_database_url
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key
```

---

### Step 2: Make sure Grok has credits

1. Go to: https://console.x.ai/team/4c2d4646-51f6-4ce4-b0a7-2099490406f7
2. Add credits to your Grok account
3. Make sure your API key is active

---

### Step 3: Restart the backend

1. Stop the backend (Ctrl+C in PowerShell)
2. Start it again:
   ```powershell
   cd physical-ai-humanoid-robotics\backend
   python -m uvicorn app.main:app --reload
   ```

You should see:
```
Using FREE local embeddings (no API costs!)
✅ Embedding model loaded! (Free and local)
```

---

### Step 4: Test it!

1. Refresh your browser
2. Open the chatbot
3. Ask: "What is Physical AI?"
4. **It should work with just Grok!** ✅

---

## 💰 Cost Breakdown

| Service | What You Need | Cost |
|---------|---------------|------|
| **Grok API** | API Key + Credits | Pay per use |
| **Embeddings** | Free local (sentence-transformers) | **$0 FOREVER** ✅ |
| **Database** | Neon (free tier) | **FREE** ✅ |
| **Vector DB** | Qdrant (free tier) | **FREE** ✅ |
| **OpenAI** | **NOT NEEDED** | **$0** ✅ |

**Total Cost:** Only Grok API usage! 🎉

---

## ✅ What This Setup Gives You

✅ **Chat Completions** → Grok API (powerful AI responses)
✅ **Document Search** → Free local embeddings (no cost!)
✅ **Chat History** → Neon Postgres (free tier)
✅ **Vector Search** → Qdrant (free tier)
✅ **No OpenAI needed** → Everything else is free!

---

## 📝 Summary

**You ONLY need:**
1. ✅ Grok API key (for chat)
2. ✅ Grok credits (to use the API)
3. ✅ Free local embeddings (already installed!)

**You DON'T need:**
- ❌ OpenAI API key
- ❌ OpenAI credits
- ❌ Any other paid services

---

## 🎯 Quick Checklist

- [ ] Grok API key in `.env`
- [ ] `USE_GROK=true` in `.env`
- [ ] `USE_FREE_EMBEDDINGS=true` in `.env`
- [ ] `USE_FREE_CHAT=false` in `.env`
- [ ] Grok account has credits
- [ ] Backend restarted
- [ ] Chatbot tested!

---

**That's it! You're using only Grok API now! 🎉**

