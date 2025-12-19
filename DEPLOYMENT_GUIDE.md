# Step-by-Step Deployment Guide

## Prerequisites
- GitHub account (create one at https://github.com if you don't have one)
- Git installed (you already have it!)

## Step 1: Create a GitHub Repository

1. Go to https://github.com and sign in
2. Click the **"+"** icon in the top right corner
3. Select **"New repository"**
4. Fill in the details:
   - **Repository name**: `physical-ai-humanoid-robotics`
   - **Description**: "A comprehensive textbook for teaching Physical AI & Humanoid Robotics"
   - **Visibility**: Choose **Public** (required for free GitHub Pages)
   - **DO NOT** check "Initialize with README" (we already have files)
5. Click **"Create repository"**
6. **Copy the repository URL** - you'll need it later (looks like: `https://github.com/YOUR_USERNAME/physical-ai-humanoid-robotics.git`)

## Step 2: Initialize Git in Your Project

Open PowerShell in the project folder and run these commands:

```powershell
# Navigate to your project folder
cd C:\Users\LENOVO\Desktop\BOOK\physical-ai-humanoid-robotics

# Initialize Git repository
git init

# Check status (you should see all your files listed)
git status
```

## Step 3: Create .gitignore File

We need to exclude unnecessary files. Create a `.gitignore` file with these contents:

```
# Dependencies
node_modules/
package-lock.json

# Build output
build/
.docusaurus/

# Environment
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Spec-kit reference (optional - you can include it if you want)
spec-kit-plus-reference/
```

## Step 4: Configure Git (if not done before)

```powershell
# Set your name (replace with your name)
git config user.name "Your Name"

# Set your email (use your GitHub email)
git config user.email "your.email@example.com"
```

## Step 5: Add All Files to Git

```powershell
# Add all files to staging
git add .

# Check what will be committed
git status
```

## Step 6: Make Your First Commit

```powershell
# Commit all files
git commit -m "Initial commit: Physical AI & Humanoid Robotics textbook"
```

## Step 7: Connect to GitHub Repository

```powershell
# Add your GitHub repository as remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/physical-ai-humanoid-robotics.git

# Verify the remote was added
git remote -v
```

## Step 8: Push to GitHub

```powershell
# Push to GitHub (this will ask for your GitHub credentials)
git branch -M main
git push -u origin main
```

**Note**: If you're asked for credentials:
- **Username**: Your GitHub username
- **Password**: Use a **Personal Access Token** (not your GitHub password)
  - Create one at: https://github.com/settings/tokens
  - Click "Generate new token (classic)"
  - Give it a name like "Deploy Token"
  - Select scope: `repo` (full control)
  - Click "Generate token"
  - **Copy the token immediately** (you won't see it again!)
  - Use this token as your password

## Step 9: Enable GitHub Pages

1. Go to your repository on GitHub: `https://github.com/YOUR_USERNAME/physical-ai-humanoid-robotics`
2. Click on **"Settings"** tab (top menu)
3. Scroll down to **"Pages"** in the left sidebar
4. Under **"Source"**, select:
   - **Branch**: `gh-pages`
   - **Folder**: `/ (root)`
5. Click **"Save"**

## Step 10: Enable GitHub Actions

The GitHub Actions workflow will automatically deploy your site:

1. Go to **"Actions"** tab in your repository
2. You should see the workflow running
3. Wait for it to complete (usually 2-5 minutes)
4. Once it's done, go back to **Settings > Pages**
5. Your site will be available at: `https://YOUR_USERNAME.github.io/physical-ai-humanoid-robotics/`

## Step 11: Verify Deployment

1. Wait 1-2 minutes after the workflow completes
2. Visit: `https://YOUR_USERNAME.github.io/physical-ai-humanoid-robotics/`
3. You should see your textbook homepage!

## Troubleshooting

### If GitHub Actions fails:
- Check the **Actions** tab for error messages
- Make sure the workflow file (`.github/workflows/deploy.yml`) is in your repository
- Verify your `docusaurus.config.ts` has correct `baseUrl` and `organizationName`

### If the site doesn't load:
- Wait a few more minutes (first deployment can take 5-10 minutes)
- Check the **Actions** tab to ensure deployment succeeded
- Verify the **Pages** settings show the correct branch (`gh-pages`)

### If you need to update the site:
Just make changes and push again:
```powershell
git add .
git commit -m "Update: description of changes"
git push
```
The GitHub Actions will automatically rebuild and redeploy!

## Next Steps

After successful deployment:
1. Share your site URL with others
2. Continue adding content (Part 2, Part 3, etc.)
3. Customize the design (logo, colors, etc.)
4. Add more features as needed

---

**Need Help?** Open an issue on GitHub or contact the Panaversity team!

