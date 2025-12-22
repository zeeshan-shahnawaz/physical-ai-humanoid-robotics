# Fix Gemini Model Error

## The Problem

The error says: `models/gemini-1.5-flash is not found for API version v1beta`

This means the model name or API version might be wrong.

## ✅ Solution: Check Available Models

I've updated the code to automatically try different model names. When you restart the backend, it will:

1. List available models
2. Try the model you specified
3. Try fallback models if needed

## 🔧 Quick Fix

### Step 1: Restart Backend

The backend should auto-reload, but if not:

1. Stop backend (Ctrl+C)
2. Start again:
   ```powershell
   cd physical-ai-humanoid-robotics\backend
   python -m uvicorn app.main:app --reload
   ```

### Step 2: Check Backend Terminal

Look for this message:
```
Available Gemini models: [...]
✅ Using Gemini model: ...
```

This will show you which models are available!

### Step 3: Update `.env` if Needed

Based on what models are available, update your `.env`:

```env
GEMINI_MODEL=gemini-pro
```

Or try:
```env
GEMINI_MODEL=models/gemini-pro
```

## 📝 Common Gemini Model Names

Try these in your `.env`:

1. `gemini-pro` (most common)
2. `models/gemini-pro` (with prefix)
3. `gemini-1.5-pro` (newer)
4. `gemini-1.5-flash` (faster)

## 🎯 What to Do

1. **Restart backend** - It will show available models
2. **Check terminal output** - See which models work
3. **Update `.env`** - Use the model that works
4. **Test chatbot** - Should work now!

---

**The code will automatically try fallback models, so it should work! 🎉**

