# Complete Workflow Guide: From Setup to Sending Invites

This guide walks you through the complete process of setting up and sending your Athens Summer Party 2026 invitations.

## Quick Overview

```
1. Set up Google Form → 2. Deploy website → 3. Configure email → 4. Send invites
     (15 min)              (20 min)            (10 min)           (5 min)
```

## Part 1: Set Up Google Form for RSVPs

**Time: ~15 minutes**

1. Follow the instructions in [docs/google_form_setup.md](google_form_setup.md)
2. Create the form with all required questions
3. Link it to a Google Sheet for response tracking
4. Get the embed code (don't embed yet - we'll do this after deploying)

**Deliverable:** Google Form URL and embed code ready to use

---

## Part 2: Deploy Website to GitHub Pages

**Time: ~20 minutes**

### 2a. Prepare hero image

Your website needs a publicly accessible hero image. Choose one option:

**Option A: Upload to Imgur (easiest)**
```powershell
# 1. Go to https://imgur.com
# 2. Upload: C:\Users\alexz\OneDrive\Pictures\Greek House\Best of Marathonodromou\Come Sit with Me.jpg
# 3. Copy the direct link (right-click image → Copy image address)
```

**Option B: Use image from repository**
```powershell
# Create images folder
New-Item -Path "website\images" -ItemType Directory -Force

# Copy your hero image
Copy-Item "C:\Users\alexz\OneDrive\Pictures\Greek House\Best of Marathonodromou\Come Sit with Me.jpg" `
          "website\images\hero.jpg"
```

### 2b. Update image path in CSS

Edit `website/styles.css` line 38:

```css
/* If using Imgur or other host: */
background-image: linear-gradient(rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0.45)), 
                  url('https://i.imgur.com/YOUR_IMAGE_ID.jpg');

/* If using local image: */
background-image: linear-gradient(rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0.45)), 
                  url('images/hero.jpg');
```

### 2c. Deploy to GitHub Pages

Follow the complete instructions in [docs/deployment_guide.md](deployment_guide.md)

Quick version:
```powershell
# Create docs folder and copy website files
New-Item -Path "docs" -ItemType Directory -Force
Copy-Item -Path "website\*" -Destination "docs\" -Recurse -Force

# Initialize git and push to GitHub
git init
git add .
git commit -m "Initial commit: Athens Summer Party 2026 website"
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main

# Then enable GitHub Pages in repo settings
```

**Deliverable:** Website live at `https://YOUR-USERNAME.github.io/YOUR-REPO/`

---

## Part 3: Embed Google Form in Website

**Time: ~5 minutes**

Once your site is deployed:

1. Open `docs/index.html` (the deployed version)
2. Find the RSVP section (search for "form-placeholder")
3. Replace the placeholder with your Google Form embed code:

```html
<!-- Replace this entire div -->
<div class="form-placeholder">...</div>

<!-- With your iframe -->
<iframe 
    src="https://docs.google.com/forms/d/e/YOUR_FORM_ID/viewform?embedded=true" 
    width="640" 
    height="900" 
    frameborder="0" 
    marginheight="0" 
    marginwidth="0">
    Loading…
</iframe>
```

4. Save and push the update:
```powershell
git add docs/index.html
git commit -m "Add Google Form for RSVP"
git push
```

**Deliverable:** Working RSVP form on your live website

---

## Part 4: Configure Email Settings

**Time: ~10 minutes**

### 4a. Set up Gmail App Password (if using Gmail)

1. Go to [Google Account Settings](https://myaccount.google.com/)
2. Security → 2-Step Verification (enable if not already)
3. Security → App passwords
4. Create new app password for "Mail"
5. Copy the 16-character password

### 4b. Update .env file

Edit `.env` in your project root:

```env
# Event Details
EVENT_TITLE=Summer in Athens 2026
EVENT_LOCATION=Athens, Greece
WEBSITE_URL=https://YOUR-USERNAME.github.io/YOUR-REPO/

# Email Configuration
SENDER_EMAIL=alexander.zarkadas@gmail.com
SENDER_NAME=Uncle Alex
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_PASSWORD=your_16_char_app_password_here

# RSVP
RSVP_DEADLINE=March 23rd, 2026
```

**Important:** Never commit `.env` to git! It's already in `.gitignore`.

**Deliverable:** Email system configured and tested

---

## Part 5: Create Guest List

**Time: ~10 minutes**

### Option A: CSV Format (recommended)

Create `data/guest_list.csv`:

```csv
name,email,first_name
John Smith,john.smith@example.com,John
Maria Garcia,maria.garcia@example.com,Maria
Alex Johnson,alex.johnson@example.com,Alex
```

### Option B: JSON Format

Create `data/guest_list.json`:

```json
{
  "guests": [
    {
      "name": "John Smith",
      "email": "john.smith@example.com",
      "first_name": "John"
    },
    {
      "name": "Maria Garcia",
      "email": "maria.garcia@example.com",
      "first_name": "Maria"
    }
  ]
}
```

Or create a sample:
```powershell
python execution/send_invites.py --create-sample
```

**Deliverable:** Guest list file ready

---

## Part 6: Generate Updated Invite

**Time: ~2 minutes**

Regenerate the invite HTML with the website link:

```powershell
python execution/generate_invite.py
```

This creates `.tmp/greece_invite.html` with the website button.

**Deliverable:** Updated email invite template

---

## Part 7: Test Email Send (Dry Run)

**Time: ~3 minutes**

Test without actually sending:

```powershell
python execution/send_invites.py `
    --guest-list data/guest_list.csv `
    --website-url https://YOUR-USERNAME.github.io/YOUR-REPO/
```

This shows you what would be sent without actually sending emails.

Review the output to confirm:
- ✓ All guests loaded correctly
- ✓ Website URL is correct
- ✓ Email subject looks good

**Deliverable:** Confirmed email workflow works

---

## Part 8: Send Test Email to Yourself

**Time: ~2 minutes**

Create a test guest list with just your email:

`data/test_guest.csv`:
```csv
name,email,first_name
Alex Test,alexander.zarkadas@gmail.com,Alex
```

Send the test:
```powershell
python execution/send_invites.py `
    --guest-list data/test_guest.csv `
    --website-url https://YOUR-USERNAME.github.io/YOUR-REPO/ `
    --send
```

Check your email and verify:
- ✓ Email received successfully
- ✓ Styling looks good
- ✓ Website link works
- ✓ Links to Google Maps work
- ✓ RSVP form is accessible

**Deliverable:** Successful test email

---

## Part 9: Send Invites to All Guests

**Time: ~5 minutes**

When you're ready to send to everyone:

```powershell
python execution/send_invites.py `
    --guest-list data/guest_list.csv `
    --website-url https://YOUR-USERNAME.github.io/YOUR-REPO/ `
    --subject "You're Invited: Summer in Athens 2026" `
    --send `
    --delay 3
```

**Breakdown:**
- `--guest-list`: Your full guest list
- `--website-url`: Your live website URL
- `--subject`: Email subject line  
- `--send`: Actually send (without this, it's a dry run)
- `--delay 3`: Wait 3 seconds between sends (prevents rate limiting)

Monitor the output for any failures.

**Deliverable:** All invitations sent! 🎉

---

## Part 10: Track RSVPs

Responses will automatically populate in your Google Sheet.

### Set up notifications:

1. Open your RSVP Google Sheet
2. Tools → Notification rules
3. Select "Any changes are made"
4. Choose email notification frequency
5. Save

You'll get notified every time someone RSVPs!

### Monitor responses:

Check your Google Sheet regularly to see:
- Who's attending
- Total guest count (including +1s)
- Dietary restrictions
- Any special requests

---

## Checklist: Before You Send

Use this checklist before sending invites:

- [ ] Google Form created and tested
- [ ] Website deployed and accessible
- [ ] RSVP form embedded in website  
- [ ] Hero image loads correctly
- [ ] All website links work (map, email, RSVP button)
- [ ] `.env` configured with correct credentials
- [ ] Guest list complete and formatted correctly
- [ ] Test email sent to yourself
- [ ] Test email looks good and links work
- [ ] Email subject line is correct
- [ ] RSVP deadline is correct in both email and website

---

## Troubleshooting

### Email sends fail
- Check SMTP password is correct app password (not regular password)
- Verify `SENDER_EMAIL` matches the account you created app password for
- Try testing with `--delay 5` (longer delay between sends)

### Website not loading
- Wait 2-3 minutes after pushing to GitHub
- Check GitHub Pages settings (Settings → Pages)
- Verify branch is `main` and folder is `/docs`

### Form not showing
- Check Google Form sharing settings (Anyone with link can respond)
- Verify iframe embed code is complete
- Test form URL directly in browser first

### Images not loading on website
- If using local images, verify they're in `docs/images/`
- If using hosted images, check URL is accessible
- Clear browser cache (Ctrl+Shift+R)

---

## Costs

Everything in this workflow is **FREE**:
- ✓ GitHub Pages: Free
- ✓ Google Forms & Sheets: Free
- ✓ Gmail SMTP: Free (up to 500/day)
- ✓ Domain (optional): ~$10-15/year

---

## Timeline Summary

Total time from start to finish: **~1.5 hours**

- Setup (Form + Website deployment): 35 min
- Configuration (Email + Guest list): 20 min
- Testing: 5 min
- Sending: 5 min
- Buffer for troubleshooting: 20 min

---

## Need Help?

- **Google Form issues:** See [docs/google_form_setup.md](google_form_setup.md)
- **Deployment issues:** See [docs/deployment_guide.md](deployment_guide.md)
- **Email issues:** Check `.env` configuration
- **General questions:** alexander.zarkadas@gmail.com

---

## Quick Reference Commands

```powershell
# Create sample guest list
python execution/send_invites.py --create-sample

# Regenerate invite HTML
python execution/generate_invite.py

# Dry run (don't send)
python execution/send_invites.py --guest-list data/guests.csv --website-url https://your-url

# Test send to yourself
python execution/send_invites.py --guest-list data/test.csv --website-url https://your-url --send

# Send to everyone
python execution/send_invites.py --guest-list data/guests.csv --website-url https://your-url --send --delay 3

# Update website
Copy-Item -Path "website\*" -Destination "docs\" -Recurse -Force
git add docs
git commit -m "Update website"
git push
```

Good luck with your party! 🎉🇬🇷
