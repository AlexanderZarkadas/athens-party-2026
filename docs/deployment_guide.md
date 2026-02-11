# Deployment Guide: GitHub Pages

This guide will help you deploy your Athens Summer Party 2026 website to GitHub Pages for free hosting.

## Prerequisites

- A GitHub account (create one at [github.com](https://github.com) if needed)
- Git installed on your computer
- Your website files ready (in the `website/` folder)

## Step 1: Create a GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click the **+** icon in the top right → **New repository**
3. Name your repository (e.g., `athens-party-2026`)
4. Choose **Public** (required for free GitHub Pages)
5. Do NOT initialize with README (we have our own files)
6. Click **Create repository**

## Step 2: Prepare Your Website Files

Before deploying, you need to update the website with the correct image path:

1. Open `website/styles.css`
2. Find the `.hero` section (around line 38)
3. Replace the background image URL with a web-hosted version:

**Option A: Use a cloud service (recommended)**
- Upload your hero image to [Imgur](https://imgur.com), [Cloudinary](https://cloudinary.com), or similar
- Replace the file:/// URL with the hosted URL:

```css
.hero {
    background-image: linear-gradient(rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0.45)), 
                      url('https://your-hosted-image-url.jpg');
    ...
}
```

**Option B: Add image to repository**
- Create a folder `website/images/`
- Copy your hero image there (rename to something simple like `hero.jpg`)
- Update the CSS:

```css
.hero {
    background-image: linear-gradient(rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0.45)), 
                      url('images/hero.jpg');
    ...
}
```

## Step 3: Initialize Git Repository Locally

Open PowerShell in your project root directory and run:

```powershell
# Navigate to your project folder
cd "C:\Users\alexz\OneDrive\Documents\Personal\AI\Alex Builds Email Solution to Invite Friends to Greece"

# Initialize git (if not already done)
git init

# Copy website files to root for GitHub Pages
# GitHub Pages serves from root or docs/ folder
Copy-Item -Path "website\*" -Destination "docs\" -Recurse -Force

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Athens Summer Party 2026 website"
```

## Step 4: Connect to GitHub and Push

Replace `YOUR-USERNAME` and `YOUR-REPO-NAME` with your GitHub username and repository name:

```powershell
# Add GitHub repository as remote
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO-NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

If prompted, sign in with your GitHub credentials.

## Step 5: Enable GitHub Pages

1. Go to your repository on GitHub
2. Click **Settings** (top menu)
3. Scroll down to **Pages** (left sidebar)
4. Under **Source**, select:
   - Branch: **main**
   - Folder: **/docs**
5. Click **Save**

GitHub will build and deploy your site. This takes 1-2 minutes.

## Step 6: Get Your Website URL

After deployment completes:
- Your site will be available at: `https://YOUR-USERNAME.github.io/YOUR-REPO-NAME/`
- GitHub will show the URL in the Pages settings

**Example:** If your username is `johnsmith` and repo is `athens-party-2026`:
- URL: `https://johnsmith.github.io/athens-party-2026/`

## Step 7: Update Your Email Invite

Now that you have the website URL, update the email workflow:

1. Set the website URL in your `.env` file:
```
WEBSITE_URL=https://YOUR-USERNAME.github.io/YOUR-REPO-NAME/
```

2. When sending emails, use:
```powershell
python execution/send_invites.py --guest-list data/guests.csv --website-url https://YOUR-USERNAME.github.io/YOUR-REPO-NAME/ --send
```

## Step 8: Embed Google Form

Don't forget to add your Google Form to the website:

1. Create your Google Form (see [docs/google_form_setup.md](google_form_setup.md))
2. Get the embed code
3. Edit `docs/index.html`
4. Replace the form placeholder with the iframe code
5. Commit and push the changes:

```powershell
git add docs/index.html
git commit -m "Add Google Form for RSVP"
git push
```

The site will automatically update in 1-2 minutes.

## Custom Domain (Optional)

Want a custom domain like `athens2026.com`?

1. Buy a domain from [Namecheap](https://www.namecheap.com), [Google Domains](https://domains.google), etc.
2. In your repo's GitHub Pages settings, enter your custom domain
3. Follow GitHub's instructions to configure DNS records

## Updating Your Website

Whenever you make changes:

```powershell
# Make your edits to files in website/ folder

# Copy updated files to docs/
Copy-Item -Path "website\*" -Destination "docs\" -Recurse -Force

# Commit and push
git add .
git commit -m "Update event details"
git push
```

Changes will be live in 1-2 minutes.

## Troubleshooting

### Site not loading
- Wait 2-3 minutes after first deploy
- Check GitHub Pages settings show green checkmark
- Ensure branch is set to `main` and folder to `/docs`

### Images not showing
- Check image URLs are correct (relative paths or hosted URLs)
- Verify images are in the `docs/images/` folder
- File paths are case-sensitive on GitHub Pages

### Form not embedded
- Google Form must be set to "Anyone with the link can respond"
- Check iframe embed code is correct
- Test form directly using its standalone URL first

### Updates not showing
- Clear browser cache (Ctrl+Shift+R)
- Check commit was pushed successfully: `git log`
- Wait 2-3 minutes for GitHub Pages to rebuild

## Alternative: Using Website Folder as Root

If you prefer to serve from the website folder directly:

```powershell
# Instead of copying to docs/, rename website to docs
Remove-Item docs -Recurse -Force -ErrorAction SilentlyContinue
Move-Item website docs

git add .
git commit -m "Restructure for GitHub Pages"
git push
```

Then in GitHub Pages settings, select `/docs` folder.

## Security Note

- Don't commit sensitive files (`.env` with passwords)
- The `.gitignore` already excludes `.env`
- Never put API keys or passwords in public repositories

## Need Help?

- [GitHub Pages Documentation](https://docs.github.com/en/pages)
- [GitHub Community Forum](https://github.community)
- Contact: alexander.zarkadas@gmail.com
