# 🚀 Simple Start Guide - Get Your Chatbot Running!

Follow these steps one by one. Don't skip any step!

---

## 📝 Step 1: Get Your API Keys (10 minutes)

You need 3 things:

### 1.1 Grok API Key
1. Open your browser
2. Go to: **https://console.x.ai**
3. Sign up (or log in if you have account)
4. Find "API Keys" section
5. Click "Create New Key"
6. **Copy the key** - Save it somewhere safe!

### 1.2 OpenAI API Key (for embeddings)
1. Open new tab
2. Go to: **https://platform.openai.com/api-keys**
3. Sign up (or log in)
4. Click "Create new secret key"
5. **Copy the key** - Save it!

### 1.3 Neon Database (free)
1. Open new tab
2. Go to: **https://neon.tech**
3. Click "Sign Up" (it's free!)
4. Create a project
5. Copy the connection string (looks like: `postgresql://...`)
6. Save it!

### 1.4 Qdrant (free)
1. Open new tab
2. Go to: **https://cloud.qdrant.io**
3. Sign up (free tier)
4. Create a cluster
5. Copy the URL and API key
6. Save both!

**✅ Done? You should have 5 things saved:**
- Grok API key
- OpenAI API key
- Neon connection string
- Qdrant URL
- Qdrant API key

---

## 📁 Step 2: Create .env File (5 minutes)

### 2.1 Go to Backend Folder
1. Open File Explorer
2. Go to: `C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend`
3. You should see files like `requirements.txt`

### 2.2 Create New File
1. Right-click in the folder
2. Click "New" → "Text Document"
3. Name it exactly: `.env` (with the dot at the start!)
4. If Windows asks "Are you sure?", click Yes

### 2.3 Copy This Text Into .env File

Open the `.env` file and paste this:

```env
GROK_API_KEY=paste_your_grok_key_here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1

OPENAI_API_KEY=paste_your_openai_key_here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
USE_GROK=true

DATABASE_URL=paste_your_neon_connection_string_here

QDRANT_URL=paste_your_qdrant_url_here
QDRANT_API_KEY=paste_your_qdrant_key_here
QDRANT_COLLECTION_NAME=physical_ai_textbook

API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io

ENVIRONMENT=development
```

### 2.4 Replace the Placeholders
Replace all the `paste_your_..._here` parts with your actual keys!

**Example:**
- Change `paste_your_grok_key_here` to your real Grok key
- Change `paste_your_openai_key_here` to your real OpenAI key
- And so on...

### 2.5 Save the File
Press `Ctrl + S` to save

**✅ Done? Your .env file should have all real keys, not "paste_your..."**

---

## 🐍 Step 3: Install Python Stuff (5 minutes)

### 3.1 Open PowerShell
1. Press `Windows Key`
2. Type: `PowerShell`
3. Press Enter

### 3.2 Go to Backend Folder
Type this and press Enter:
```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend
```

### 3.3 Install Packages
Type this and press Enter:
```powershell
pip install -r requirements.txt
```

**Wait for it to finish!** It might take 2-3 minutes.

**✅ Done? You should see "Successfully installed..." at the end**

---

## 📚 Step 4: Add Book Content (5 minutes)

### 4.1 Still in PowerShell
Make sure you're in the `backend` folder

### 4.2 Run This Command
Type this and press Enter:
```powershell
python scripts/ingest_content.py
```

**Wait for it to finish!** It will:
- Read your book files
- Create embeddings
- Save to Qdrant

You'll see messages like:
- "Found X markdown files"
- "Processing: docs/..."
- "Ingestion complete!"

**✅ Done? You should see "Ingestion complete!" at the end**

---

## 🖥️ Step 5: Start Backend Server (2 minutes)

### 5.1 Still in PowerShell
Make sure you're still in the `backend` folder

### 5.2 Start Server
Type this and press Enter:
```powershell
uvicorn app.main:app --reload
```

**You should see:**
```
INFO: Uvicorn running on http://0.0.0.0:8000
```

**✅ Done? Keep this window open! Don't close it!**

---

## 🌐 Step 6: Test Backend (2 minutes)

### 6.1 Open Browser
1. Open Chrome/Firefox/Edge
2. Go to: **http://localhost:8000/docs**

### 6.2 You Should See
A page with "Physical AI Textbook RAG API" and lots of buttons

**✅ Done? If you see the API page, backend is working!**

---

## 📖 Step 7: Start Frontend (2 minutes)

### 7.1 Open NEW PowerShell Window
1. Press `Windows Key`
2. Type: `PowerShell`
3. Press Enter (opens a NEW window)

### 7.2 Go to Project Folder
Type this and press Enter:
```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics
```

### 7.3 Start Frontend
Type this and press Enter:
```powershell
npm start
```

**Wait 30-60 seconds!** You'll see:
```
Local: http://localhost:3000
```

**✅ Done? Browser should open automatically to http://localhost:3000**

---

## 💬 Step 8: Test Chatbot (2 minutes)

### 8.1 Look for Chatbot Button
1. On the website (http://localhost:3000)
2. Look at **bottom right corner**
3. You should see a **purple/blue circular button** 💬

### 8.2 Click It
Click the button - chatbot window should open!

### 8.3 Ask a Question
Type: "What is Physical AI?"
Click "Send"

**Wait for answer!**

**✅ Done? If you get an answer, everything works! 🎉**

---

## 🎉 Success Checklist

- [ ] Step 1: Got all 5 API keys
- [ ] Step 2: Created .env file with real keys
- [ ] Step 3: Installed Python packages
- [ ] Step 4: Ran ingestion script
- [ ] Step 5: Backend server running
- [ ] Step 6: Can see API docs page
- [ ] Step 7: Frontend running
- [ ] Step 8: Chatbot works!

---

## ❌ If Something Goes Wrong

### Backend won't start?
- Check `.env` file has all keys filled in
- Make sure no "paste_your..." left
- Check PowerShell shows no errors

### Chatbot button not showing?
- Check browser console (Press F12)
- Look for red errors
- Make sure backend is running (Step 5)

### "No answer" or errors?
- Check backend window for errors
- Make sure ingestion ran (Step 4)
- Verify all API keys are correct

### Can't install packages?
- Try: `python -m pip install --upgrade pip`
- Then try Step 3 again

---

## 📞 Need Help?

1. **Check error messages** - They usually tell you what's wrong
2. **Make sure both windows are open** - Backend AND Frontend
3. **Verify all keys** - Double-check your .env file

---

## 🎯 Quick Commands Reference

**Start Backend:**
```powershell
cd backend
uvicorn app.main:app --reload
```

**Start Frontend:**
```powershell
npm start
```

**Ingest Content:**
```powershell
cd backend
python scripts/ingest_content.py
```

---

**You got this! Follow each step carefully! 🚀**

