# Fix DATABASE_URL Error

## Problem
The DATABASE_URL in your .env file is either:
- Empty
- Has placeholder text (like "your_neon_connection_string_here")
- Has wrong format

## Solution

### Step 1: Check Your .env File

Open your `.env` file and check the `DATABASE_URL` line.

**It should look like this:**
```env
DATABASE_URL=postgresql://user:password@ep-xxx.region.aws.neon.tech/dbname?sslmode=require
```

**NOT like this:**
```env
DATABASE_URL=your_neon_connection_string_here
DATABASE_URL=
DATABASE_URL=postgresql://
```

### Step 2: Get Your Neon Connection String

1. Go to: https://console.neon.tech
2. Log in
3. Click on your project
4. Click "Connection Details" or "Connection String"
5. Copy the **full connection string**
6. It should start with: `postgresql://`

### Step 3: Update .env File

1. Open `.env` file
2. Find the line: `DATABASE_URL=...`
3. Replace it with your actual Neon connection string
4. Make sure there are NO spaces around the `=`
5. Save the file

### Step 4: Restart Backend

After fixing, restart the backend:
1. Press `Ctrl + C` to stop the server
2. Run again: `python -m uvicorn app.main:app --reload`

---

## Example of Correct DATABASE_URL

```env
DATABASE_URL=postgresql://username:password@ep-cool-darkness-123456.us-east-2.aws.neon.tech/neondb?sslmode=require
```

**Important:**
- Must start with `postgresql://`
- Must have username, password, host, database name
- Must end with `?sslmode=require`

---

## Quick Check

Run this to test your connection string:

```powershell
python -c "from sqlalchemy import create_engine; from app.core.config import settings; engine = create_engine(settings.DATABASE_URL); print('✅ Connection string is valid!')"
```

If you get an error, your DATABASE_URL is wrong.

