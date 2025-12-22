# ⚠️ Gemini Embeddings Quota Exceeded - Solutions

## The Problem

Gemini free tier has **very limited quota** for embeddings:
- **Limit: 0 requests** (as shown in error)
- This means embeddings are not available on free tier!

## ✅ Solutions

### Option 1: Use Free Local Embeddings (RECOMMENDED - FREE!)

**Best option** - No API limits, completely free!

Update your `.env`:

```env
# Use free local embeddings instead
USE_GEMINI_EMBEDDINGS=false
USE_FREE_EMBEDDINGS=true

# Still use Gemini for chat
USE_GEMINI=true
```

Then:
1. Re-run ingestion: `python scripts/ingest_content.py`
2. It will use free local embeddings (384 dimensions)
3. Collection will auto-recreate with correct dimensions

**Cost:** $0 forever! ✅

---

### Option 2: Wait and Retry Later

The code now has retry logic with delays:
- Will retry 3 times with exponential backoff
- Adds delays between requests
- But free tier quota is 0, so this won't help much

---

### Option 3: Upgrade Gemini API Plan

1. Go to: https://ai.google.dev/pricing
2. Upgrade to paid plan
3. Get higher quota for embeddings

**Cost:** Pay per use

---

## 🎯 Recommended Setup

**Use Gemini for chat, free embeddings for search:**

```env
# Gemini for chat (works on free tier)
GEMINI_API_KEY=your-key
USE_GEMINI=true

# Free local embeddings (no quota limits!)
USE_GEMINI_EMBEDDINGS=false
USE_FREE_EMBEDDINGS=true
```

**Benefits:**
- ✅ Gemini chat: Free tier available
- ✅ Free embeddings: No limits, no cost
- ✅ Best of both worlds!

---

## 📝 Quick Fix

1. **Update `.env`:**
   ```env
   USE_GEMINI_EMBEDDINGS=false
   USE_FREE_EMBEDDINGS=true
   ```

2. **Re-run ingestion:**
   ```powershell
   python scripts/ingest_content.py
   ```

3. **Done!** Everything works with free embeddings! 🎉

---

**The code now has retry logic, but free tier quota is 0, so Option 1 (free embeddings) is best!**

