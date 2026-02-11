# Quick Reference Card

## Essential Commands

### Generate Email Invite
```powershell
python execution/generate_invite.py
```
Output: `.tmp/greece_invite.html`

### Create Sample Guest List
```powershell
python execution/send_invites.py --create-sample
```
Output: `data/guest_list_sample.csv`

### Test Email (Dry Run)
```powershell
python execution/send_invites.py `
    --guest-list data/guest_list.csv `
    --website-url https://your-url
```

### Send Test Email to Yourself
```powershell
# Create data/test.csv with just your email first
python execution/send_invites.py `
    --guest-list data/test.csv `
    --website-url https://your-url `
    --send
```

### Send All Invites
```powershell
python execution/send_invites.py `
    --guest-list data/guest_list.csv `
    --website-url https://your-url `
    --send `
    --delay 3
```

### Deploy Website Updates
```powershell
# After editing files in website/
Copy-Item -Path "website\*" -Destination "docs\" -Recurse -Force
git add docs
git commit -m "Update website"
git push
```

## Guest List Format

### CSV (data/guest_list.csv)
```csv
name,email,first_name
John Smith,john@example.com,John
Maria Garcia,maria@example.com,Maria
```

### JSON (data/guest_list.json)
```json
{
  "guests": [
    {
      "name": "John Smith",
      "email": "john@example.com",
      "first_name": "John"
    }
  ]
}
```

## Important Files

- **`.env`** - Email credentials (DO NOT COMMIT!)
- **`data/guest_list.csv`** - Your guest list
- **`website/`** - Website source files
- **`docs/`** - Deployed website (on GitHub Pages)
- **`.tmp/greece_invite.html`** - Generated email template

## URLs to Know

- **Gmail App Passwords:** https://myaccount.google.com/apppasswords
- **Google Forms:** https://forms.google.com
- **GitHub:** https://github.com
- **Your Website:** https://YOUR-USERNAME.github.io/YOUR-REPO/

## Troubleshooting

**Emails not sending?**
- Check SMTP_PASSWORD in `.env` (use app password, not main password)
- Verify SENDER_EMAIL matches Gmail account

**Website not updating?**
- Run: `Copy-Item -Path "website\*" -Destination "docs\" -Recurse -Force`
- Commit and push: `git add docs; git commit -m "Update"; git push`
- Wait 2-3 minutes for GitHub to rebuild

**Form not showing?**
- Check iframe code is complete in `docs/index.html`
- Verify form is set to "Anyone with link can respond"

## Workflow Checklist

- [ ] Google Form created
- [ ] Website deployed to GitHub Pages
- [ ] Form embedded in website
- [ ] `.env` configured with email settings
- [ ] Guest list created
- [ ] Test email sent successfully
- [ ] All invites sent
- [ ] RSVP tracking set up

## Support

- **Complete Workflow:** [docs/complete_workflow.md](docs/complete_workflow.md)
- **Deployment Help:** [docs/deployment_guide.md](docs/deployment_guide.md)
- **Form Setup:** [docs/google_form_setup.md](docs/google_form_setup.md)
