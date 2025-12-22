# 🔒 Remove Secret from Git History

## The Problem
The `.env` file with API keys is in an old commit. We need to remove it from git history.

## ✅ Solution: Remove from History

### Option 1: Use Git Filter-Branch (Recommended)

```powershell
cd physical-ai-humanoid-robotics

# Remove .env from all commits in history
git filter-branch --force --index-filter "git rm --cached --ignore-unmatch backend/.env" --prune-empty --tag-name-filter cat -- --all

# Force push (WARNING: This rewrites history!)
git push --force --all
```

---

### Option 2: Use BFG Repo-Cleaner (Easier)

1. Download BFG: https://rtyley.github.io/bfg-repo-cleaner/
2. Run:
```powershell
java -jar bfg.jar --delete-files backend/.env
git reflog expire --expire=now --all
git gc --prune=now --aggressive
git push --force
```

---

### Option 3: Allow Secret (NOT RECOMMENDED - Security Risk!)

Only if you can't rewrite history:
1. Click the link GitHub provided
2. Allow the secret (but this is NOT secure!)

---

## ✅ Recommended: Option 1

Run these commands:

```powershell
cd physical-ai-humanoid-robotics
git filter-branch --force --index-filter "git rm --cached --ignore-unmatch backend/.env" --prune-empty --tag-name-filter cat -- --all
git push --force --all
```

**Note:** This rewrites git history. If others are using this repo, coordinate with them first!

---

## 🎯 After Fixing

1. Your `.env` is now safe (in `.gitignore`)
2. History is clean (no secrets)
3. Push will work!

---

**Run Option 1 commands to fix it! 🚀**

