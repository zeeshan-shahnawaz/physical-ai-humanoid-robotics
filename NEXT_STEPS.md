# Next Steps - You Have Grok & OpenAI Keys! 🎉

## ✅ What You Have:
- ✅ Grok API key
- ✅ OpenAI API key

## 📋 What You Need Next:
- Neon database (FREE - 2 minutes)
- Qdrant (FREE - 2 minutes)

---

## 🚀 Step-by-Step:

### Step 1: Get Neon Database (2 minutes)

1. Go to: **https://neon.tech**
2. Click "Sign Up" (it's free!)
3. Sign up with GitHub/Google/Email
4. Click "Create Project"
5. Name it: `physical-ai-chatbot`
6. After creation, you'll see a connection string
7. **Copy the connection string** - It looks like:
   ```
   postgresql://user:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require
   ```
8. Save it somewhere!

**✅ Done? You should have a connection string saved!**

---

### Step 2: Get Qdrant (2 minutes)

1. Go to: **https://cloud.qdrant.io**
2. Click "Sign Up" (free tier available)
3. Sign up with GitHub/Google/Email
4. Click "Create Cluster"
5. Choose **Free Tier**
6. Name it: `physical-ai-textbook`
7. After creation, you'll see:
   - **Cluster URL** (like: `https://xxx.qdrant.io`)
   - **API Key** (click "Show" to reveal it)
8. **Copy both** and save them!

**✅ Done? You should have Qdrant URL and API key saved!**

---

### Step 3: Create .env File (3 minutes)

1. Open File Explorer
2. Go to: `C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend`
3. Right-click → New → Text Document
4. Name it exactly: `.env` (with the dot!)
5. Open it with Notepad
6. Copy and paste this:

```env
GROK_API_KEY=paste_your_grok_key_here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

OPENAI_API_KEY=paste_your_openai_key_here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

DATABASE_URL=paste_your_neon_connection_string_here

QDRANT_URL=paste_your_qdrant_url_here
QDRANT_API_KEY=paste_your_qdrant_api_key_here
QDRANT_COLLECTION_NAME=physical_ai_textbook

API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io
ENVIRONMENT=development
```

7. **Replace the placeholders:**
   - Replace `paste_your_grok_key_here` with your Grok key
   - Replace `paste_your_openai_key_here` with your OpenAI key
   - Replace `paste_your_neon_connection_string_here` with Neon connection string
   - Replace `paste_your_qdrant_url_here` with Qdrant URL
   - Replace `paste_your_qdrant_api_key_here` with Qdrant API key

8. Save the file (Ctrl + S)

**✅ Done? Your .env file should have all real keys, no "paste_your..." left!**

---

### Step 4: Install Python Packages (5 minutes)

1. Open PowerShell
2. Type this and press Enter:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend
```

3. Type this and press Enter:

```powershell
pip install -r requirements.txt
```

4. **Wait for it to finish!** (2-3 minutes)
5. You should see "Successfully installed..." at the end

**✅ Done? Packages are installed!**

---

### Step 5: Add Book Content (5-10 minutes)

Still in PowerShell (backend folder):

1. Type this and press Enter:

```powershell
python scripts/ingest_content.py
```

2. **Wait for it to finish!** You'll see:
   - "Found X markdown files"
   - "Processing: docs/..."
   - "Generating embeddings..."
   - "Ingestion complete!"

**Note:** This uses your OpenAI $5 free credit (very cheap, about $0.10-0.50)

**✅ Done? You should see "Ingestion complete!"**

---

### Step 6: Start Backend Server (2 minutes)

Still in PowerShell (backend folder):

1. Type this and press Enter:

```powershell
uvicorn app.main:app --reload
```

2. **Keep this window open!** You should see:
   ```
   INFO: Uvicorn running on http://0.0.0.0:8000
   ```

**✅ Done? Backend is running!**

---

### Step 7: Test Backend (1 minute)

1. Open your browser
2. Go to: **http://localhost:8000/docs**
3. You should see the API documentation page

**✅ Done? Backend is working!**

---

### Step 8: Start Frontend (2 minutes)

1. Open a **NEW** PowerShell window
2. Type this and press Enter:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics
```

3. Type this and press Enter:

```powershell
npm start
```

4. **Wait 30-60 seconds**
5. Browser should open automatically to http://localhost:3000

**✅ Done? Frontend is running!**

---

### Step 9: Test Chatbot! (2 minutes)

1. On the website (http://localhost:3000)
2. Look at **bottom right corner**
3. You should see a **purple/blue circular button** 💬
4. Click it!
5. Chatbot window opens!
6. Type: "What is Physical AI?"
7. Click "Send"
8. **Wait for answer!**

**✅ Done? If you get an answer, everything works! 🎉**

---

## 🎯 Quick Checklist

- [ ] Step 1: Got Neon database connection string
- [ ] Step 2: Got Qdrant URL and API key
- [ ] Step 3: Created .env file with all keys
- [ ] Step 4: Installed Python packages
- [ ] Step 5: Ran ingestion script
- [ ] Step 6: Backend running (one PowerShell window)
- [ ] Step 7: Can see API docs page
- [ ] Step 8: Frontend running (another PowerShell window)
- [ ] Step 9: Chatbot works!

---

## 🆘 If Something Goes Wrong

### Backend won't start?
- Check `.env` file has all keys filled in
- Make sure no "paste_your..." left
- Check PowerShell for error messages

### Chatbot button not showing?
- Press F12 in browser
- Look for red errors in console
- Make sure backend is running (Step 6)

### "No answer" or errors?
- Check backend PowerShell window for errors
- Make sure ingestion completed (Step 5)
- Verify all API keys are correct in .env

---

## 📞 Need Help?

Tell me which step you're on and what error you see!

**Start with Step 1 - Get your Neon database!** 🚀

