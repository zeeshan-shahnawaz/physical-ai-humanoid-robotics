# 🚀 Setup Gemini Embeddings - Complete Guide

## ✅ Using Gemini API for Both Chat AND Embeddings!

**Perfect Setup:**
- **Gemini API** → For chat completions (answering questions)
- **Gemini API** → For embeddings (document search)
- **Everything uses Gemini!** 🎉

---

## 🚀 Step-by-Step Setup

### Step 1: Update your `.env` file

Open `backend/.env` and set:

```env
# Gemini API (for BOTH chat and embeddings)
GEMINI_API_KEY=AIza-your-gemini-api-key-here
GEMINI_MODEL=gemini-pro
USE_GEMINI=true

# Use Gemini for embeddings
USE_GEMINI_EMBEDDINGS=true
USE_FREE_EMBEDDINGS=false

# Disable other services
USE_GROK=false
USE_FREE_CHAT=false

# Database (you already have these)
DATABASE_URL=your_neon_database_url
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_api_key
```

---

### Step 2: Delete and Recreate Qdrant Collection

**Important:** Gemini embeddings have a different dimension (768) than free embeddings (384) or OpenAI (1536).

You need to recreate your Qdrant collection:

1. **Option 1: Delete via code** (easiest)
   - The code will automatically detect dimension mismatch and recreate the collection
   - Just restart the backend and it will handle it

2. **Option 2: Delete manually**
   - Go to your Qdrant dashboard
   - Delete the collection: `physical_ai_textbook`
   - The code will recreate it with the correct dimension

---

### Step 3: Re-run Ingestion

After updating `.env`, you need to re-ingest your content with Gemini embeddings:

```powershell
cd physical-ai-humanoid-robotics\backend
python scripts/ingest_content.py
```

This will:
- Use Gemini embeddings (768 dimensions)
- Ingest all your textbook content
- Store in Qdrant with correct dimensions

---

### Step 4: Restart Backend

```powershell
cd physical-ai-humanoid-robotics\backend
python -m uvicorn app.main:app --reload
```

You should see:
```
Using Gemini embeddings
✅ Successfully initialized Gemini model: gemini-pro
```

---

### Step 5: Test it!

1. Refresh your browser
2. Open the chatbot
3. Ask: "What is Physical AI?"
4. **Everything now uses Gemini!** ✅

---

## 💰 Cost Breakdown

| Service | What You Need | Cost |
|---------|---------------|------|
| **Gemini Chat** | API Key | **FREE** tier available ✅ |
| **Gemini Embeddings** | Same API Key | **FREE** tier available ✅ |
| **Database** | Neon (free tier) | **FREE** ✅ |
| **Vector DB** | Qdrant (free tier) | **FREE** ✅ |

**Total Cost:** **FREE** (Gemini has generous free tier!) 🎉

---

## ✅ What This Setup Gives You

✅ **Chat Completions** → Gemini API
✅ **Document Embeddings** → Gemini API (768 dimensions)
✅ **Vector Search** → Qdrant (with correct dimensions)
✅ **Chat History** → Neon Postgres
✅ **Everything Unified** → One API key for everything!

---

## 📝 Your Complete `.env` File

```env
# Gemini API (for everything!)
GEMINI_API_KEY=AIza-your-key-here
GEMINI_MODEL=gemini-pro
USE_GEMINI=true
USE_GEMINI_EMBEDDINGS=true

# Disable other services
USE_FREE_EMBEDDINGS=false
USE_GROK=false
USE_FREE_CHAT=false

# Database
DATABASE_URL=your_neon_url
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_key
```

---

## 🎯 Quick Checklist

- [ ] Updated `.env` with `USE_GEMINI_EMBEDDINGS=true`
- [ ] Set `USE_FREE_EMBEDDINGS=false`
- [ ] Restarted backend
- [ ] Re-ran ingestion script
- [ ] Tested chatbot!

---

## ⚠️ Important Notes

1. **Dimension Change**: Gemini embeddings are 768 dimensions (different from free/OpenAI)
2. **Re-ingestion Required**: You MUST re-run the ingestion script after switching
3. **Collection Auto-Recreation**: The code will automatically recreate the Qdrant collection if dimensions don't match

---

**That's it! You're now using Gemini for everything! 🎉**

