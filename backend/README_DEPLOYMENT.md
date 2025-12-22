# 🚀 Backend Deployment Guide

## Quick Deploy to Railway (FREE)

### Step 1: Sign Up
1. Go to https://railway.app
2. Sign up with GitHub (free tier!)

### Step 2: Create Project
1. Click "New Project"
2. Select "Deploy from GitHub repo"
3. Choose: `physical-ai-humanoid-robotics`

### Step 3: Configure Service
1. Railway auto-detects Python
2. Set **Root Directory**: `backend`
3. Railway will use the `Procfile` automatically

### Step 4: Add Environment Variables
Click "Variables" tab and add:

```env
GEMINI_API_KEY=your-gemini-key
GEMINI_MODEL=gemini-2.5-flash
USE_GEMINI=true
USE_FREE_EMBEDDINGS=true
USE_GEMINI_EMBEDDINGS=false
DATABASE_URL=your-neon-url
QDRANT_URL=your-qdrant-url
QDRANT_API_KEY=your-qdrant-key
CORS_ORIGINS=https://panaversity.github.io,https://zeeshan-shahnawaz.github.io
```

### Step 5: Deploy
- Railway auto-deploys on push
- Wait for "Deployed" ✅
- Copy your URL: `https://your-app.railway.app`

### Step 6: Update Frontend
Update `src/theme/Root.tsx` with your Railway URL!

---

## Alternative: Render.com

1. Sign up: https://render.com
2. New Web Service → Connect GitHub
3. Settings:
   - Root Directory: `backend`
   - Build: `pip install -r requirements.txt`
   - Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Add environment variables (same as above)
5. Deploy → Get URL

---

## Test Deployment

Visit: `https://your-backend-url.railway.app/health`

Should return: `{"status": "healthy"}`

---

**That's it! Your backend is live! 🎉**

