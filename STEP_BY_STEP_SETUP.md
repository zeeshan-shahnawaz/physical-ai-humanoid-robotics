# Step-by-Step RAG Chatbot Setup Guide

Follow these steps in order to set up your RAG chatbot.

## ✅ Step 1: Set Up Accounts (15-20 minutes)

### 1.1 OpenAI Account
1. Go to: https://platform.openai.com
2. Sign up or log in
3. Click on your profile → "View API keys"
4. Click "Create new secret key"
5. Name it: "Textbook Chatbot"
6. **Copy the key** (starts with `sk-`) - Save it somewhere safe!
7. ⚠️ You won't see it again, so save it now!

### 1.2 Neon Postgres Database
1. Go to: https://neon.tech
2. Click "Sign Up" (free tier available)
3. Create a new project
4. Name it: "physical-ai-chatbot"
5. After creation, you'll see a connection string
6. **Copy the connection string** - It looks like:
   ```
   postgresql://user:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require
   ```
7. Save it!

### 1.3 Qdrant Cloud
1. Go to: https://cloud.qdrant.io
2. Sign up (free tier available)
3. Click "Create Cluster"
4. Choose free tier
5. Name it: "physical-ai-textbook"
6. After creation, you'll see:
   - **Cluster URL** (like: `https://xxx.qdrant.io`)
   - **API Key** (click to reveal)
7. **Copy both** and save them!

---

## ✅ Step 2: Configure Backend (10 minutes)

### 2.1 Navigate to Backend Folder
Open PowerShell and run:
```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend
```

### 2.2 Create .env File
1. Create a new file named `.env` in the `backend` folder
2. Copy this template and fill in your values:

```env
# OpenAI Configuration
OPENAI_API_KEY=sk-your-key-here

# Neon Postgres Database
DATABASE_URL=postgresql://your-connection-string-here

# Qdrant Configuration
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-qdrant-api-key-here
QDRANT_COLLECTION_NAME=physical_ai_textbook

# FastAPI Configuration
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io

# Environment
ENVIRONMENT=development
```

3. Replace all the placeholder values with your actual keys/URLs
4. Save the file

### 2.3 Install Python Dependencies

**Option A: Using Python directly**
```powershell
pip install -r requirements.txt
```

**Option B: Using Virtual Environment (Recommended)**
```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt
```

If you get errors, try:
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## ✅ Step 3: Ingest Book Content (5-10 minutes)

This step adds all your textbook content to the vector database.

### 3.1 Run the Ingestion Script

Make sure you're in the `backend` folder, then run:

```powershell
python scripts/ingest_content.py
```

**What this does:**
- Reads all markdown files from `docs` folder
- Splits them into chunks
- Generates embeddings (uses OpenAI API - costs money)
- Stores in Qdrant

**Expected output:**
```
Found X markdown files
Processing: docs/intro.md
Processing: docs/part1/chapter1-...
Generating embeddings for batch 1...
Adding to Qdrant...
Ingestion complete!
```

**Note:** This may take a few minutes and will use OpenAI API credits (~$0.10-0.50 depending on content size).

---

## ✅ Step 4: Start Backend Server (2 minutes)

### 4.1 Start the Server

In the `backend` folder, run:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 4.2 Test the API

1. Open your browser
2. Go to: http://localhost:8000/docs
3. You should see the API documentation (Swagger UI)
4. Try the `/health` endpoint to test

**Keep this terminal window open!** The server needs to keep running.

---

## ✅ Step 5: Test Chatbot Locally (5 minutes)

### 5.1 Start Docusaurus

Open a **NEW** PowerShell window:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics
npm start
```

Wait for it to start (usually takes 30-60 seconds).

### 5.2 Test the Chatbot

1. Open: http://localhost:3000
2. Look for the chatbot button in the **bottom right corner** (purple/blue circular button)
3. Click it to open the chatbot
4. Try asking: "What is Physical AI?"
5. Wait for the response

**If it works:** ✅ You're ready to deploy!

**If it doesn't work:**
- Check backend is running (Step 4)
- Check browser console for errors (F12)
- Verify `.env` file has correct values

---

## ✅ Step 6: Deploy Backend (15-20 minutes)

### Option A: Railway (Easiest - Recommended)

1. Go to: https://railway.app
2. Sign up with GitHub
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Select your `physical-ai-humanoid-robotics` repository
6. Railway will detect it's a Python project
7. Click on the service → "Variables" tab
8. Add all your environment variables from `.env`:
   - `OPENAI_API_KEY`
   - `DATABASE_URL`
   - `QDRANT_URL`
   - `QDRANT_API_KEY`
   - `QDRANT_COLLECTION_NAME`
   - `CORS_ORIGINS` (add your GitHub Pages URL)
9. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
10. Set root directory: `backend`
11. Deploy!
12. Copy your Railway URL (like: `https://your-app.railway.app`)

### Option B: Render

1. Go to: https://render.com
2. Sign up
3. Click "New" → "Web Service"
4. Connect your GitHub repo
5. Configure:
   - **Name**: physical-ai-chatbot
   - **Root Directory**: `backend`
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. Add environment variables (same as Railway)
7. Deploy!
8. Copy your Render URL

---

## ✅ Step 7: Update Frontend API URL (5 minutes)

### 7.1 Update Root Component

Edit: `src/theme/Root.tsx`

Find this line:
```typescript
const apiUrl = 
  typeof window !== 'undefined' 
    ? (window as any).CHATBOT_API_URL || process.env.CHATBOT_API_URL || 'http://localhost:8000'
    : 'http://localhost:8000';
```

Change to your deployed backend URL:
```typescript
const apiUrl = 
  typeof window !== 'undefined' 
    ? (window as any).CHATBOT_API_URL || 'https://your-railway-url.railway.app'
    : 'https://your-railway-url.railway.app';
```

Replace `your-railway-url.railway.app` with your actual backend URL.

### 7.2 Update CORS in Backend

Make sure your backend `.env` (or Railway/Render environment variables) includes:
```
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io
```

---

## ✅ Step 8: Deploy Frontend (5 minutes)

### 8.1 Commit and Push Changes

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics
git add .
git commit -m "Add RAG chatbot integration"
git push
```

### 8.2 GitHub Actions Will Deploy

- GitHub Actions will automatically build and deploy
- Check the "Actions" tab in your GitHub repo
- Wait for it to complete (2-5 minutes)

### 8.3 Test Live Site

1. Go to: https://zeeshan-shahnawaz.github.io/physical-ai-humanoid-robotics/
2. Click the chatbot button
3. Test it!

---

## ✅ Step 9: Re-ingest Content (If Needed)

If you add new content to the book, re-run ingestion:

```powershell
cd backend
python scripts/ingest_content.py
```

---

## 🎉 You're Done!

Your RAG chatbot is now live and working!

## 📋 Quick Checklist

- [ ] Step 1: Set up OpenAI, Neon, Qdrant accounts
- [ ] Step 2: Create `.env` file with all credentials
- [ ] Step 3: Install Python dependencies
- [ ] Step 4: Run content ingestion script
- [ ] Step 5: Start backend server
- [ ] Step 6: Test locally with Docusaurus
- [ ] Step 7: Deploy backend to Railway/Render
- [ ] Step 8: Update frontend API URL
- [ ] Step 9: Deploy frontend (push to GitHub)
- [ ] Step 10: Test live site!

## 🆘 Troubleshooting

### Backend won't start
- Check `.env` file exists and has all values
- Verify Python dependencies installed
- Check for error messages in terminal

### Chatbot not appearing
- Check browser console (F12) for errors
- Verify backend is running
- Check API URL is correct

### "No answers" or errors
- Verify OpenAI API key is valid
- Check content was ingested (Step 3)
- Check backend logs for errors
- Verify Qdrant connection

### CORS errors
- Add your frontend URL to `CORS_ORIGINS` in backend
- Restart backend after changing

## 📞 Need Help?

1. Check error messages in:
   - Backend terminal
   - Browser console (F12)
   - GitHub Actions logs

2. Verify all environment variables are set correctly

3. Make sure all services are running

---

**Good luck! 🚀**

