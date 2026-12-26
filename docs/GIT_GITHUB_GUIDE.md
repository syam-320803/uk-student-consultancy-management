# Git and GitHub Guide

## A. Install and configure Git
Download Git from https://git-scm.com/downloads

Then open VS Code Terminal and configure your identity:

```bash
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
```

Check installation:
```bash
git --version
```

## B. Create a GitHub repository
1. Sign in at https://github.com/
2. Click the **+** icon, then **New repository**.
3. Repository name: `uk-student-consultancy-management`
4. Add description: `Django portal for student consultancy operations`.
5. Choose Public or Private.
6. Do not initialise with README if you already have this project README.
7. Click **Create repository**.
8. Copy the repository HTTPS URL.

## C. Push this local project to GitHub
Open the terminal inside the project root (the folder containing manage.py):

```bash
git init
git add .
git status
git commit -m "Initial commit: Django consultancy management portal"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/uk-student-consultancy-management.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your actual GitHub username and use your repository URL.

## D. Push later changes
Whenever you modify your code:

```bash
git status
git add .
git commit -m "Add student search and dashboard updates"
git push
```

## E. Useful Git commands
```bash
git status                 # See changed files
git add .                  # Stage all changes
git add consultancy/       # Stage one folder
git commit -m "message"   # Save a commit
git log --oneline          # View commit history
git remote -v              # View remote repository
git pull                   # Get latest remote changes
git branch                 # List branches
```

## F. Important safety checks
- Never commit passwords, API keys, secret keys or real student data.
- Keep `.env`, database files and uploaded private documents out of Git.
- Use fake demo records in screenshots and sample data.
- Review `git status` before every commit.
- Make the GitHub repository private if it contains office-owned code or confidential information.
- Get permission from your employer before uploading company code, branding, student data or internal workflows to a personal GitHub account.
