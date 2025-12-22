# Complete Setup Guide - Grok + OpenAI Free Tier

## ✅ What You're Using:

1. **Grok API** - For chat/completions (you have the key!)
2. **OpenAI Free Tier** - $5 free credit for embeddings (enough for testing!)
3. **Neon Postgres** - Free tier
4. **Qdrant Cloud** - Free tier
5. **FastAPI** - Backend (free)
6. **Docusaurus** - Frontend (free)

---

## 🚀 Step-by-Step Setup

### Step 1: Get All Your Keys (15 minutes)

#### 1.1 Grok API Key ✅
- You already have this!
- Save it somewhere safe

#### 1.2 OpenAI Free Tier ($5 Credit)
1. Go to: **https://platform.openai.com**
2. Sign up (if new) or log in
3. Go to: **https://platform.openai.com/api-keys**
4. Click "Create new secret key"
5. Copy it - **You get $5 free credit!**
6. This is enough for embeddings (very cheap!)

#### 1.3 Neon Database (FREE)
1. Go to: **https://neon.tech**
2. Sign up (free forever!)
3. Create a project
4. Copy the connection string
5. Looks like: `postgresql://user:pass@host.neon.tech/dbname?sslmode=require`

#### 1.4 Qdrant Cloud (FREE)
1. Go to: **https://cloud.qdrant.io**
2. Sign up (free tier)
3. Create a cluster
4. Copy:
   - **URL** (like: `https://xxx.qdrant.io`)
   - **API Key** (click to reveal)

**✅ You should have 5 things:**
- Grok API key
- OpenAI API key ($5 free credit)
- Neon connection string
- Qdrant URL
- Qdrant API key

---

### Step 2: Create .env File (5 minutes)

1. Go to: `C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend`
2. Create new file named: `.env`
3. Copy this template:

```env
# Grok API (for chat) - You have this!
GROK_API_KEY=xai-your-grok-key-here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

# OpenAI API (for embeddings) - $5 free credit!
OPENAI_API_KEY=sk-your-openai-key-here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# Neon Database (FREE)
DATABASE_URL=postgresql://user:pass@host.neon.tech/dbname?sslmode=require

# Qdrant Cloud (FREE)
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-qdrant-api-key-here
QDRANT_COLLECTION_NAME=physical_ai_textbook

# Server Config
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io
ENVIRONMENT=development
```

4. **Replace all placeholders** with your real keys!
5. Save the file

---

### Step 3: Install Python Packages (5 minutes)

Open PowerShell:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend
pip install -r requirements.txt
```

Wait for it to finish!

---

### Step 4: Add Book Content to Qdrant (5-10 minutes)

In the same PowerShell:

```powershell
python scripts/ingest_content.py
```

**What this does:**
- Reads all your book markdown files
- Creates embeddings using OpenAI ($5 free credit - very cheap!)
- Stores them in Qdrant (free)

**Cost:** About $0.10-0.50 from your $5 free credit (plenty left!)

Wait for "Ingestion complete!"

---

### Step 5: Start Backend Server (2 minutes)

Still in PowerShell (backend folder):

```powershell
uvicorn app.main:app --reload
```

**Keep this window open!** You should see:
```
INFO: Uvicorn running on http://0.0.0.0:8000
```

---

### Step 6: Test Backend (1 minute)

1. Open browser
2. Go to: **http://localhost:8000/docs**
3. You should see the API documentation page

**✅ Backend is working!**

---

### Step 7: Start Frontend (2 minutes)

Open **NEW** PowerShell window:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics
npm start
```

Wait 30-60 seconds. Browser should open to http://localhost:3000

---

### Step 8: Test Chatbot! (2 minutes)

1. On the website, look at **bottom right corner**
2. Click the **purple circular button** 💬
3. Chatbot window opens!
4. Try: "What is Physical AI?"
5. Click Send
6. **Wait for answer!**

**✅ If you get an answer, everything works! 🎉**

---

## 💰 Cost Breakdown

| Service | Cost | What You Have |
|---------|------|---------------|
| Grok API | Free/Paid | Your key ✅ |
| OpenAI Embeddings | $5 free credit | Enough for testing! ✅ |
| Neon Database | FREE | Free tier ✅ |
| Qdrant | FREE | Free tier ✅ |
| **TOTAL** | **~$0** | Everything covered! ✅ |

**Note:** OpenAI embeddings are very cheap. Your $5 credit will last a long time!

---

## 🎯 Features You Have

✅ **RAG Chatbot** - Answers questions using book content
✅ **Text Selection** - Select text and ask about it
✅ **Conversation History** - Remembers your chat
✅ **Source Citations** - Shows where answers came from
✅ **FastAPI Backend** - Fast and reliable
✅ **Neon Postgres** - Stores chat history
✅ **Qdrant** - Vector search for content

---

## ✅ Quick Checklist

- [ ] Got Grok API key ✅
- [ ] Got OpenAI API key ($5 free credit)
- [ ] Got Neon database connection string
- [ ] Got Qdrant URL and API key
- [ ] Created .env file with all keys
- [ ] Installed Python packages
- [ ] Ran ingestion script
- [ ] Backend running (one PowerShell window)
- [ ] Frontend running (another PowerShell window)
- [ ] Chatbot works!

---

## 🆘 Troubleshooting

### "OpenAI API key invalid"
- Check you copied the full key
- Make sure it starts with `sk-`
- Verify it's active in OpenAI dashboard

### "Grok API error"
- Check Grok key is correct
- Verify model name is `grok-beta` or `grok-1`
- Check base URL is `https://api.x.ai/v1`

### "No answer from chatbot"
- Check backend is running (Step 5)
- Check browser console (F12) for errors
- Verify ingestion completed (Step 4)
- Check backend terminal for errors

### "Out of OpenAI credits"
- Check usage: https://platform.openai.com/usage
- Embeddings are cheap - $5 should last long!
- If needed, add more credits (very cheap)

---

## 📝 Next Steps After Setup

1. **Test thoroughly** - Ask various questions
2. **Test text selection** - Select text and ask about it
3. **Deploy backend** - Railway/Render (free tiers)
4. **Update frontend** - Point to deployed backend
5. **Deploy frontend** - Already on GitHub Pages!

---

## 🎉 You're Ready!

Follow the steps above and you'll have a working RAG chatbot!

**Start with Step 1 - Get your OpenAI free tier key!** 🚀

