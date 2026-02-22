# GitHub Repository Setup Guide

## Step 1: Create a GitHub Repository

1. Go to [github.com/new](https://github.com/new)
2. **Repository name**: `hotel-room` (or your preferred name)
3. **Description**: "Airbnb Clone - Django Web Application"
4. **Public or Private**: Choose based on preference
5. **Initialize with**: Leave unchecked (we have existing code)
6. Click **Create Repository**

## Step 2: Initialize Git Locally

In your project root directory:

```bash
# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Production-ready Airbnb clone with PostgreSQL and Docker support"

# Add GitHub remote (replace YOUR_USERNAME and your-repo-name)
git remote add origin https://github.com/YOUR_USERNAME/your-repo-name.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 3: Configure GitHub Secrets (For CI/CD)

If using GitHub Actions for automatic deployment:

1. Go to **Settings** → **Secrets and variables** → **Actions**
2. Click **New repository secret**
3. Add these secrets:
   - `HEROKU_API_KEY`: Your Heroku API token
   - `HEROKU_EMAIL`: Your Heroku email
   - `HEROKU_APP_NAME`: Your Heroku app name

## Step 4: Enable GitHub Pages (Optional)

1. Go to **Settings** → **Pages**
2. Select `main` branch as source
3. Save

## Step 5: Branch Protection Rules (Optional)

1. Go to **Settings** → **Branches**
2. Add rule for `main` branch:
   - Require pull request reviews
   - Require status checks to pass
   - Require branches to be up to date

## Step 6: Ongoing Git Workflow

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Make changes and commit
git add .
git commit -m "Description of changes"

# Push branch
git push origin feature/your-feature-name

# Create Pull Request on GitHub
# After review and approval, merge to main
```

## Step 7: Automated Deployment

Once CI/CD is configured:
- Push to `main` automatically triggers tests
- On success, automatically deploys to Heroku
- View deployment status in **Actions** tab

## Common Git Commands

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/your-repo-name.git

# Check status
git status

# View commit history
git log --oneline

# Undo last commit (before push)
git reset --soft HEAD~1

# Update from remote
git pull origin main

# Force push (only if necessary)
git push -f origin main
```

## .gitignore Rules

Your `.gitignore` file already excludes:
- `.env` (environment variables)
- `__pycache__/` (Python cache)
- `*.pyc` (compiled Python)
- `db.sqlite3` (local SQLite database)
- `/media/` (uploaded files)
- `/staticfiles/` (collected static files)
- `.venv/` (virtual environment)
- IDE settings (`.vscode/`, `.idea/`)

## Repository Structure on GitHub

```
your-repo-name/
├── .github/
│   └── workflows/
│       └── django-ci-cd.yml
├── .gitignore
├── .env (local only - not pushed)
├── README.md
├── DEPLOYMENT.md
├── Dockerfile
├── docker-compose.yml
├── docker-compose.prod.yml
├── requirements.txt
├── Procfile
├── runtime.txt
├── nginx.conf
├── airbnb_clone/
│   ├── accounts/
│   ├── properties/
│   ├── bookings/
│   ├── templates/
│   └── ...
└── manage.py
```

## GitHub Features to Use

### Issues
- Track bugs, features, tasks
- Assign to team members
- Use labels for organization

### Pull Requests
- Request code review before merging
- Enable status checks to pass
- Use for all changes to main branch

### Projects
- Create boards for sprint planning
- Organize and prioritize work
- Track progress visually

### Wiki
- Document setup instructions
- Create deployment guides
- Maintain architecture diagrams

### Releases
- Tag stable versions
- Include changelog
- Make available for download

## Collaboration Tips

1. **Use branches** for all work
2. **Create PMRs** for review
3. **Write clear commit messages**
4. **Keep commits atomic** (one feature per commit)
5. **Update documentation** with code changes
6. **Test before pushing** (use GitHub Actions)
7. **Review others' code** (request changes if needed)
8. **Use issues** for tracking work
9. **Tag releases** for milestones
10. **Keep main branch stable**

## Troubleshooting

### "fatal: not a git repository"
```bash
git init
```

### "Permission denied (publickey)"
- Add SSH key to GitHub: Settings → SSH and GPG keys → New SSH key
- Or use HTTPS with personal access token

### "Your branch is behind origin/main"
```bash
git pull origin main
```

### Accidentally pushed sensitive data
```bash
# Don't commit .env again
git rm --cached .env
git add .gitignore
git commit -m "Remove .env from tracking"
git push
```

---

**Now your project is ready for GitHub and production deployment! 🚀**
