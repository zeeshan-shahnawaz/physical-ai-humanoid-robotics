# Switch from Grok to OpenAI

## The Problem
Your Grok API account doesn't have credits. The error says:
```
Your newly created team doesn't have any credits or licenses yet.
```

## Solution: Switch to OpenAI

### Step 1: Edit your `.env` file

Open `backend/.env` and change:

```env
# Change this:
USE_GROK=true

# To this:
USE_GROK=false
```

### Step 2: Make sure OpenAI API key is set

In your `.env` file, make sure you have:

```env
OPENAI_API_KEY=sk-your-actual-openai-key-here
```

### Step 3: Restart the backend

1. Stop the backend (Ctrl+C in the PowerShell window)
2. Start it again:
   ```powershell
   cd backend
   python -m uvicorn app.main:app --reload
   ```

### Step 4: Test the chatbot

1. Refresh your browser
2. Open the chatbot
3. Ask a question
4. It should work now! ✅

---

## Alternative: Add Credits to Grok

If you want to use Grok instead:
1. Go to: https://console.x.ai/team/4c2d4646-51f6-4ce4-b0a7-2099490406f7
2. Purchase credits
3. Keep `USE_GROK=true` in your `.env` file

---

## Which is Better?

- **OpenAI**: More reliable, better documentation, widely used
- **Grok**: Newer, may have different capabilities

For now, I recommend using OpenAI since you already have the API key!

