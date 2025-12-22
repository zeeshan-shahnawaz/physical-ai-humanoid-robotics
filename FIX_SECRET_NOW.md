# 🔒 Fix Secret in Git History - QUICK FIX

## ✅ Simple Solution (3 Commands)

Since you only have 3 commits, we'll edit the commit that added `.env`:

### Step 1: Start Interactive Rebase

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics
git rebase -i ad46e1a^
```

This opens an editor. Change `pick` to `edit` for commit `ad46e1a`, then save and close.

### Step 2: Remove .env from That Commit

```powershell
git rm --cached backend/.env
git commit --amend --no-edit
git rebase --continue
```

### Step 3: Force Push

```powershell
git push --force
```

---

## 🎯 OR: Use This One-Liner (Easier!)

```powershell
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics
git filter-branch --force --index-filter "git rm --cached --ignore-unmatch backend/.env" --prune-empty --tag-name-filter cat -- --all
git push --force
```

---

## ⚠️ Important

- This rewrites git history
- You'll need to use `--force` to push
- If you're the only one using this repo, it's safe!

---

**Run the one-liner above - it's the easiest! 🚀**

