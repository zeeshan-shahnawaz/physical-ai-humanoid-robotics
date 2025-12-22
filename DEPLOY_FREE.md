# 🚀 FREE Deployment Guide - Submit to Professor!

## ✅ What We're Deploying

1. **Frontend** → Already on GitHub Pages ✅
2. **Backend** → Deploy to Railway (FREE!) 🆓

---

## 🎯 Step 1: Deploy Backend to Railway (FREE)

### Option A: Railway (Recommended - Easiest)

1. **Sign up**: Go to https://railway.app
   - Sign up with GitHub (free tier available!)

2. **Create New Project**:
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository: `physical-ai-humanoid-robotics`

3. **Configure Service**:
   - Railway will detect it's a Python project
   - Set **Root Directory**: `backend`
   - Set **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

4. **Add Environment Variables**:
   - Click on your service → Variables tab
   - Add all your `.env` variables:
     ```
     GEMINI_API_KEY=your-key
     GEMINI_MODEL=gemini-2.5-flash
     USE_GEMINI=true
     USE_FREE_EMBEDDINGS=true
     USE_GEMINI_EMBEDDINGS=false
     DATABASE_URL=your-neon-url
     QDRANT_URL=your-qdrant-url
     QDRANT_API_KEY=your-qdrant-key
     CORS_ORIGINS=https://panaversity.github.io,https://zeeshan-shahnawaz.github.io
     ```

5. **Deploy**:
   - Railway will automatically deploy
   - Wait for "Deployed" status
   - Copy your backend URL (like: `https://your-app.railway.app`)

---

### Option B: Render (Alternative FREE option)

1. **Sign up**: https://render.com
2. **New Web Service** → Connect GitHub repo
3. **Settings**:
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. **Add Environment Variables** (same as Railway)
5. **Deploy** → Get URL

---

## 🎯 Step 2: Update Frontend to Use Deployed Backend

After you get your backend URL (e.g., `https://your-app.railway.app`):

1. **Update `src/theme/Root.tsx`**:
   - Change API URL to your deployed backend
   - Or use environment variable

2. **Rebuild and redeploy frontend**:
   ```powershell
   npm run build
   git add .
   git commit -m "Update backend URL for production"
   git push
   ```

---

## 🎯 Step 3: Update CORS Settings

Make sure your backend CORS includes your GitHub Pages URL:
- `https://panaversity.github.io`
- `https://zeeshan-shahnawaz.github.io`

---

## 📝 Final Submission Link

**Your textbook URL:**
```
https://panaversity.github.io/physical-ai-humanoid-robotics/
```

**Backend API URL:**
```
https://your-app.railway.app (or render.com)
```

---

## ✅ Checklist

- [ ] Backend deployed to Railway/Render
- [ ] Environment variables added
- [ ] Backend URL copied
- [ ] Frontend updated with backend URL
- [ ] Frontend redeployed to GitHub Pages
- [ ] Tested chatbot on live site
- [ ] Submitted link to professor!

---

**Let me know when you've deployed the backend and I'll help update the frontend! 🚀**

