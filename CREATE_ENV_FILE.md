# How to Create .env File - Step by Step

## Method 1: Using Notepad (Easiest)

### Step 1: Open Notepad
1. Press `Windows Key`
2. Type: `notepad`
3. Press Enter

### Step 2: Copy This Template
Copy everything below:

```env
GROK_API_KEY=
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

OPENAI_API_KEY=
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

DATABASE_URL=
QDRANT_URL=
QDRANT_API_KEY=
QDRANT_COLLECTION_NAME=physical_ai_textbook

API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io
ENVIRONMENT=development
```

### Step 3: Paste in Notepad
- Paste the template into Notepad

### Step 4: Fill in Your Keys
Replace the empty values with your actual keys:

- After `GROK_API_KEY=` → paste your Grok key
- After `OPENAI_API_KEY=` → paste your OpenAI key  
- After `DATABASE_URL=` → paste your Neon connection string
- After `QDRANT_URL=` → paste your Qdrant URL
- After `QDRANT_API_KEY=` → paste your Qdrant API key

**Example:**
```env
GROK_API_KEY=xai-abc123xyz...
OPENAI_API_KEY=sk-abc123xyz...
DATABASE_URL=postgresql://user:pass@host.neon.tech/dbname?sslmode=require
QDRANT_URL=https://xxx.qdrant.io
QDRANT_API_KEY=abc123xyz...
```

### Step 5: Save the File
1. Click "File" → "Save As"
2. Navigate to: `C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend`
3. In "File name" box, type: `.env` (with the dot!)
4. In "Save as type", select: "All Files (*.*)"
5. Click "Save"

**Important:** Make sure the filename is exactly `.env` (not `.env.txt`)

---

## Method 2: Using PowerShell (Alternative)

Open PowerShell and run:

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend
notepad .env
```

Then follow Step 2-5 above.

---

## ✅ Verify .env File Created

1. Go to: `C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics\backend`
2. You should see `.env` file
3. Right-click → Open with Notepad
4. Check all your keys are there (no empty values)

---

## 🎯 What Your .env Should Look Like:

```env
GROK_API_KEY=xai-your-actual-grok-key-here
GROK_MODEL=grok-beta
GROK_BASE_URL=https://api.x.ai/v1
USE_GROK=true

OPENAI_API_KEY=sk-your-actual-openai-key-here
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

DATABASE_URL=postgresql://user:pass@host.neon.tech/dbname?sslmode=require
QDRANT_URL=https://your-cluster.qdrant.io
QDRANT_API_KEY=your-actual-qdrant-key-here
QDRANT_COLLECTION_NAME=physical_ai_textbook

API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,https://zeeshan-shahnawaz.github.io
ENVIRONMENT=development
```

**Make sure:**
- ✅ No empty values (except the ones that already have defaults)
- ✅ No extra spaces before/after the `=`
- ✅ Keys are complete (not cut off)
- ✅ File is saved as `.env` (not `.env.txt`)

---

## 🚀 After Creating .env File:

Continue with the next steps in `NEXT_STEPS.md`:
- Step 4: Install packages
- Step 5: Run ingestion
- Step 6: Start backend
- Step 7: Start frontend
- Step 8: Test!

