# 🚀 STEP-BY-STEP: Deploy for FREE & Submit!

## ✅ Current Status

- ✅ **Frontend**: Already live on GitHub Pages!
- ⏳ **Backend**: Need to deploy (5 minutes)

---

## 📋 STEP 1: Deploy Backend to Railway (FREE)

### 1.1 Sign Up (1 minute)
1. Go to: **https://railway.app**
2. Click **"Start a New Project"**
3. Sign up with **GitHub** (free tier!)

### 1.2 Create Project (1 minute)
1. Click **"New Project"**
2. Select **"Deploy from GitHub repo"**
3. Find and select: **`physical-ai-humanoid-robotics`**
4. Click **"Deploy Now"**

### 1.3 Configure Service (2 minutes)
1. Railway will detect Python automatically ✅
2. Click on your service
3. Go to **Settings** tab
4. Set **Root Directory**: `backend`
5. Railway will use the `Procfile` automatically ✅

### 1.4 Add Environment Variables (2 minutes)
1. Click **Variables** tab
2. Click **"New Variable"**
3. Add these one by one:

```env
GEMINI_API_KEY=your-gemini-api-key-here
GEMINI_MODEL=gemini-2.5-flash
USE_GEMINI=true
USE_FREE_EMBEDDINGS=true
USE_GEMINI_EMBEDDINGS=false
DATABASE_URL=your-neon-database-url
QDRANT_URL=your-qdrant-url
QDRANT_API_KEY=your-qdrant-api-key
CORS_ORIGINS=https://panaversity.github.io
```

**Copy these from your local `.env` file!**

### 1.5 Wait for Deploy (1 minute)
1. Railway will automatically deploy
2. Wait for **"Deployed"** status ✅
3. Click on your service → **Settings** → **Generate Domain**
4. Copy your URL: `https://your-app-name.railway.app`

---

## 📋 STEP 2: Update Frontend (1 minute)

### 2.1 Edit Root.tsx
1. Open: `src/theme/Root.tsx`
2. Find this line (around line 35):
   ```typescript
   return process.env.REACT_APP_API_URL || 'https://your-backend-url.railway.app';
   ```
3. Replace `'https://your-backend-url.railway.app'` with your actual Railway URL
4. Save the file

### 2.2 Commit and Push
```powershell
cd physical-ai-humanoid-robotics
git add .
git commit -m "Update backend URL for production deployment"
git push
```

---

## 📋 STEP 3: Wait for GitHub Pages (2 minutes)

1. GitHub Actions will automatically rebuild
2. Wait 2-3 minutes
3. Check: https://github.com/panaversity/physical-ai-humanoid-robotics/actions
4. Wait for green checkmark ✅

---

## 📋 STEP 4: Test Everything (1 minute)

1. Visit: **https://panaversity.github.io/physical-ai-humanoid-robotics/**
2. Open chatbot (purple button bottom right)
3. Ask: **"What is Physical AI?"**
4. Should work! ✅

---

## 📝 STEP 5: Submit to Professor!

**Your Live Textbook URL:**
```
https://panaversity.github.io/physical-ai-humanoid-robotics/
```

**What to Include:**
- ✅ Complete Physical AI & Humanoid Robotics textbook
- ✅ RAG chatbot integrated (answers using textbook content)
- ✅ Chat history and source citations
- ✅ Deployed on GitHub Pages (frontend) + Railway (backend)
- ✅ All features working!

---

## ✅ Final Checklist

- [ ] Backend deployed to Railway
- [ ] Environment variables added
- [ ] Backend URL copied
- [ ] Frontend updated with backend URL
- [ ] Frontend pushed to GitHub
- [ ] GitHub Pages updated (check Actions)
- [ ] Tested chatbot on live site
- [ ] **SUBMITTED TO PROFESSOR!** 🎉

---

## 🆘 Troubleshooting

### Backend not working?
- Check Railway logs: Click service → Logs tab
- Test backend: `https://your-app.railway.app/health` (should return `{"status": "healthy"}`)

### Chatbot not connecting?
- Check browser console (F12) for errors
- Verify backend URL is correct in `Root.tsx`
- Check CORS settings include your GitHub Pages URL

### Still issues?
- Share the error and I'll help fix it!

---

**Total time: ~10 minutes! You got this! 🚀**

