# Revert to Grok & OpenAI

## ✅ Configuration

I've reverted the code to use Grok and OpenAI. Now you need to:

### Step 1: Update your `.env` file

Open `backend/.env` and make sure you have:

```env
# Grok API (for chat)
GROK_API_KEY=your_grok_api_key_here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

# OpenAI API (for embeddings)
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# Disable free chat
USE_FREE_CHAT=false

# Use OpenAI embeddings (not free local)
USE_FREE_EMBEDDINGS=false
```

### Step 2: Make sure you have credits

**Grok:**
- You need credits in your Grok account
- Go to: https://console.x.ai/team/4c2d4646-51f6-4ce4-b0a7-2099490406f7
- Add credits if needed

**OpenAI:**
- You need credits in your OpenAI account
- Go to: https://platform.openai.com/account/billing
- Add credits if needed

### Step 3: Restart the backend

1. Stop the backend (Ctrl+C in PowerShell)
2. Start it again:
   ```powershell
   cd physical-ai-humanoid-robotics\backend
   python -m uvicorn app.main:app --reload
   ```

### Step 4: Test it

1. Refresh your browser
2. Open the chatbot
3. Ask: "What is Physical AI?"
4. It should work with Grok now! ✅

---

## 📝 Your `.env` should have:

```env
# Grok (for chat)
GROK_API_KEY=xai-your-grok-key
USE_GROK=true
USE_FREE_CHAT=false

# OpenAI (for embeddings)
OPENAI_API_KEY=sk-your-openai-key
USE_FREE_EMBEDDINGS=false

# Database
DATABASE_URL=your_neon_url
QDRANT_URL=your_qdrant_url
QDRANT_API_KEY=your_qdrant_key
```

---

## ⚠️ Important Notes:

1. **Grok needs credits** - Make sure your Grok account has credits
2. **OpenAI needs credits** - Make sure your OpenAI account has credits
3. **Free embeddings disabled** - Now using OpenAI embeddings (costs money)
4. **Free chat disabled** - Now using Grok for chat (costs money)

---

## 💰 Cost:

- **Grok API**: Pay per use (check pricing)
- **OpenAI Embeddings**: Very cheap (~$0.0001 per 1K tokens)
- **Total**: Very low cost for testing

---

**After updating `.env` and restarting, your chatbot will use Grok and OpenAI! 🎉**

