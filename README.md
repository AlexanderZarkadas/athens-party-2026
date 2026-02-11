# Greece Summer Party Invite - Complete System

Your complete invitation system is ready! This includes email invites, a website, and RSVP tracking.

## 📁 Directory Structure

```
├── CLAUDE.md                      # Architecture & principles
├── README.md                      # This file
├── .env                           # Environment variables (edit with your details)
├── .gitignore                     # What to exclude from version control
├── directives/
│   └── create_greece_invite.md   # The "what to do" - instruction set
├── execution/
│   ├── generate_invite.py        # Generate HTML email invite
│   └── send_invites.py            # Send emails to guest list
├── website/                       # Event website (deploy to GitHub Pages)
│   ├── index.html                 # Website homepage
│   ├── styles.css                 # Website styling
│   └── script.js                  # Interactive features
├── docs/                          # Documentation & guides
│   ├── complete_workflow.md       # Step-by-step workflow guide
│   ├── deployment_guide.md        # GitHub Pages deployment
│   └── google_form_setup.md       # RSVP form setup
├── data/                          # Your guest lists (create this)
└── .tmp/                          # Generated files (invites, etc.)
```

## 🚀 Quick Start

**First time? Follow the complete workflow:** [docs/complete_workflow.md](docs/complete_workflow.md)

### Fast Track (3 steps)

#### 1. Set up Google Form (15 min)
Follow [docs/google_form_setup.md](docs/google_form_setup.md) to create your RSVP form

#### 2. Deploy Website (20 min)
```powershell
# Update image path in website/styles.css first!
# Then deploy to GitHub Pages:
New-Item -Path "docs" -ItemType Directory -Force
Copy-Item -Path "website\*" -Destination "docs\" -Recurse -Force
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```
See full instructions: [docs/deployment_guide.md](docs/deployment_guide.md)

#### 3. Send Invites (10 min)
```powershell
# Configure .env with your email settings
# Create your guest list in data/guest_list.csv
# Then send:
python execution/send_invites.py `
    --guest-list data/guest_list.csv `
    --website-url https://YOUR-USERNAME.github.io/YOUR-REPO/ `
    --send
```What You Get

### ✓ Professional Event Website
- Beautiful, responsive design matching your invite
- Event details, schedule, travel info
- Embedded Google Form for easy RSVPs
- Hosted for FREE on GitHub Pages

### ✓ Email Workflow
- Automated email sending with personalization
- Support for CSV/JSON guest lists
- Website link button in emails
- Dry-run testing before sending

### ✓ RSVP Management
- Google Form for collecting responses
- Automatic Google Sheet tracking
- Email notifications for new RSVPs
- Dietary restrictions and guest counts

### ✓ Complete Documentation
- Step-by-step workflow guide
- GitHub Pages deployment instructions
- Google Form setup guide
- Troubleshooting tip
- Different invites for close friends vs. acquaintances
- Modify the directive or execution script to handle variants

## 🎯 How This System Works

**You set the goal** → I read the directive → **Execute the scripts** → You get results

**Directives** (Layer 1): `directives/create_greece_invite.md` contains:
- ✓ Goal & inputs
- ✓ Process steps
- ✓ �️ Key Features

### Email Invites
- HTML email template with header image
- Personalized greetings (uses first names)
- Website link button for RSVP
- Batch sending with rate limiting
- Test mode (dry run) before sending

### Event Website
- Hero section with your photo
- Event details and schedule
- Travel & accommodation information
- Interactive timeline
- Smooth scrolling and animations
- Fully responsive (mobile-friendly)

### RSVP System
- Google Forms integration
- Automatic response tracking in Google Sheets
- Collects: attendance, guest count, dietary restrictions
- Email notifications for new responses

## 📧 Email Configuration (Gmail)

1. Enable 2-factor authentication in Google Account
2. Create app-specific password: https://myaccount.google.com/apppasswords
3. Add to `.env`:
   ```
   SENDER_EMAIL=alexander.zarkadas@gmail.com
   SENDER_NAME=Uncle Alex
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   SMTP_PASSWORD=your_app_password_here
   WEBSITE_URL=https://your-username.github.io/your-repo/t/cost info
- Add website/booking links

## 📧 Email Configuration (Gmail Example)

1. Enable 2-factor authentication in Google Account
2. Create an app-specific password: https://myaccount.google.com/apppasswords
3. Add to `.env`:
   ```
   SMTP_SERVER=smtp.gmail.com
   SMTP_PORT=587
   SMTP_PASSWORD=your-16-character-app-password
   SENDER_EMAIL=your-email@gmail.com
   ```

## ✅ You're Set!

The environment is ready. Start by:
1. Editing `.env` with your event details
2. Running `python execution/generate_invite.py` to see the template
3. Asking me to help with the next steps (sending, RSVPs, variants, etc.)

Questions? Check `directives/create_greece_invite.md` or ask!
