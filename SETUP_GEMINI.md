# 🚀 Setup Gemini API - Complete Guide

## ✅ Using Gemini API for Chat + Free Local Embeddings

**Perfect Setup:**
- **Gemini API** → For chat completions (answering questions)
- **Free Local Embeddings** → For document search (completely free, no API needed!)

This means you **ONLY need Gemini API key** - everything else is free! 🎉

---

## 🚀 Step-by-Step Setup

### Step 1: Get Gemini API Key

1. Go to: **https://makersuite.google.com/app/apikey**
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key (starts with `AIza...`)

---

### Step 2: Install Gemini Package

```powershell
cd physical-ai-humanoid-robotics\backend
pip install google-generativeai
```

---

### Step 3: Update your `.env` file

Open `backend/.env` and set:

```env
# Gemini API (REQUIRED - for chat)
GEMINI_API_KEY=AIza-your-gemini-api-key-here
GEMINI_MODEL=gemini-pro
USE_GEMINI=true

# Disable other chat services
USE_GROK=false
USE_FREE_CHAT=false

# Use FREE local embeddings (no OpenAI needed!)
USE_FREE_EMBEDDINGS=true

# OpenAI (OPTIONAL - leave empty, not needed!)
OPENAI_API_KEY=
```

---

### Step 4: Restart the backend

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

### Step 5: Test it!

1. Refresh your browser
2. Open the chatbot
3. Ask: "What is Physical AI?"
4. **It should work with Gemini now!** ✅

---

## 💰 Cost Breakdown

| Service | What You Need | Cost |
|---------|---------------|------|
| **Gemini API** | API Key (free tier available!) | **FREE** for reasonable usage ✅ |
| **Embeddings** | Free local (sentence-transformers) | **$0 FOREVER** ✅ |
| **Database** | Neon (free tier) | **FREE** ✅ |
| **Vector DB** | Qdrant (free tier) | **FREE** ✅ |
| **OpenAI** | **NOT NEEDED** | **$0** ✅ |

**Total Cost:** **FREE** (Gemini has generous free tier!) 🎉

---

## ✅ What This Setup Gives You

✅ **Chat Completions** → Gemini API (powerful AI responses)
✅ **Document Search** → Free local embeddings (no cost!)
✅ **Chat History** → Neon Postgres (free tier)
✅ **Vector Search** → Qdrant (free tier)
✅ **No OpenAI/Grok needed** → Everything else is free!

---

## 📝 Your Complete `.env` File

```env
# Gemini API (for chat)
GEMINI_API_KEY=AIza-your-key-here
GEMINI_MODEL=gemini-pro
USE_GEMINI=true

# Disable other services
USE_GROK=false
USE_FREE_CHAT=false

# Free embeddings
USE_FREE_EMBEDDINGS=true

# Database
DATABASE_URL=your_neon_database_url
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key
```

---

## 🎯 Quick Checklist

- [ ] Got Gemini API key from https://makersuite.google.com/app/apikey
- [ ] Installed: `pip install google-generativeai`
- [ ] Added `GEMINI_API_KEY` to `.env`
- [ ] Set `USE_GEMINI=true` in `.env`
- [ ] Set `USE_FREE_EMBEDDINGS=true` in `.env`
- [ ] Backend restarted
- [ ] Chatbot tested!

---

## 🆘 Troubleshooting

### "Gemini service not available"
- Install: `pip install google-generativeai`

### "GEMINI_API_KEY is required"
- Check your `.env` file has `GEMINI_API_KEY=...`
- Make sure the key starts with `AIza`

### "Quota exceeded"
- Gemini free tier has limits
- Check usage: https://makersuite.google.com/app/apikey
- Wait a bit or upgrade if needed

---

**That's it! You're using Gemini API now! 🎉**

