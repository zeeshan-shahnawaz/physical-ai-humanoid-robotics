# 🚀 QUICK DEPLOYMENT GUIDE - Submit to Professor!

## ✅ Your Textbook is Already Live!

**Frontend URL:** https://panaversity.github.io/physical-ai-humanoid-robotics/

---

## 🎯 Step 1: Deploy Backend (5 minutes)

### Option A: Railway (Easiest - FREE!)

1. **Go to**: https://railway.app
2. **Sign up** with GitHub (free!)
3. **New Project** → "Deploy from GitHub repo"
4. **Select**: `physical-ai-humanoid-robotics`
5. **Settings**:
   - Root Directory: `backend`
   - (Railway auto-detects everything else!)
6. **Variables Tab** → Add these:
   ```
   GEMINI_API_KEY=your-key
   GEMINI_MODEL=gemini-2.5-flash
   USE_GEMINI=true
   USE_FREE_EMBEDDINGS=true
   USE_GEMINI_EMBEDDINGS=false
   DATABASE_URL=your-neon-url
   QDRANT_URL=your-qdrant-url
   QDRANT_API_KEY=your-qdrant-key
   CORS_ORIGINS=https://panaversity.github.io
   ```
7. **Wait for deploy** → Copy URL (like: `https://your-app.railway.app`)

---

### Option B: Render (Alternative FREE!)

1. **Go to**: https://render.com
2. **Sign up** → New Web Service
3. **Connect GitHub** → Select repo
4. **Settings**:
   - Root Directory: `backend`
   - Build: `pip install -r requirements.txt`
   - Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. **Environment** → Add variables (same as Railway)
6. **Deploy** → Copy URL

---

## 🎯 Step 2: Update Frontend (2 minutes)

After you get your backend URL (e.g., `https://your-app.railway.app`):

1. **Edit**: `src/theme/Root.tsx`
2. **Find this line**:
   ```typescript
   return process.env.REACT_APP_API_URL || 'https://your-backend-url.railway.app';
   ```
3. **Replace** `'https://your-backend-url.railway.app'` with your actual Railway/Render URL
4. **Save**

---

## 🎯 Step 3: Redeploy Frontend (1 minute)

```powershell
cd physical-ai-humanoid-robotics
git add .
git commit -m "Update backend URL for production"
git push
```

GitHub Actions will automatically rebuild and deploy!

---

## 🎯 Step 4: Test Everything

1. **Wait 2-3 minutes** for GitHub Pages to update
2. **Visit**: https://panaversity.github.io/physical-ai-humanoid-robotics/
3. **Open chatbot** → Ask: "What is Physical AI?"
4. **Should work!** ✅

---

## 📝 Submit to Professor

**Your Live Textbook URL:**
```
https://panaversity.github.io/physical-ai-humanoid-robotics/
```

**Features to Mention:**
- ✅ Complete textbook with chapters
- ✅ RAG chatbot integrated
- ✅ Answers questions using textbook content
- ✅ Chat history saved
- ✅ Source citations
- ✅ Deployed on GitHub Pages (frontend) + Railway (backend)

---

## ✅ Quick Checklist

- [ ] Backend deployed to Railway/Render
- [ ] Backend URL copied
- [ ] Frontend updated with backend URL
- [ ] Frontend pushed to GitHub
- [ ] Tested chatbot on live site
- [ ] Submitted link! 🎉

---

## 🆘 If Backend Doesn't Work

1. **Check Railway/Render logs** for errors
2. **Verify environment variables** are set correctly
3. **Test backend directly**: `https://your-backend-url.railway.app/health`
4. **Check CORS** - make sure your GitHub Pages URL is in CORS_ORIGINS

---

**Follow these steps and you'll be done in 10 minutes! 🚀**

