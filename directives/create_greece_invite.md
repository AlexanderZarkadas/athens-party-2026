# Create Greece Summer Party Invite

## Goal
Create and send a compelling party invite for a summer gathering in Greece to friends.

## Inputs
- **Guest List**: Names and email addresses of invitees
- **Event Details**: 
  - Dates (month/year for summer)
  - Location(s) in Greece
  - Theme/vibe
  - Budget/cost information (if shared)
  - Accommodation details (if booked)
  - Activities planned
  - RSVP deadline

## Process

### Step 1: Collect Information
- Gather guest list from user
- Confirm event dates, location(s), and key details
- Determine if creating individual invite or group email

### Step 2: Design Invite
- Create HTML email template (compelling, visually appealing)
- Include all key event details
- Build sense of excitement/FOMO
- Clear call-to-action (RSVP mechanism)

### Step 3: Send or Export
- **Option A**: Send emails directly via `send_email` tool
- **Option B**: Export HTML template for manual sending
- **Option C**: Create Google Doc/Sheet with invite for sharing

## Tools/Scripts
- `execution/generate_invite.py` - Create HTML email template
- `send_email` tool - Send invites (requires SMTP config in .env)
- `create_sheet` tool - Track RSVPs in Google Sheets

## Edge Cases
- Multiple groups (close friends vs. acquaintances) → create variants
- International guest list → include visa/travel info if needed
- Budget sensitivity → mention cost-sharing or group discounts
- Existing accommodations → room assignments or group housing info

## Environment Variables Required
- `SENDER_EMAIL` - Your email address
- `SMTP_SERVER` - SMTP server (e.g., gmail, outlook)
- `SMTP_PASSWORD` - App password or SMTP credential
- `GOOGLE_SHEET_ID` - (Optional) Google Sheet for RSVP tracking

## Outputs
- **Primary**: Sent emails to invitees (or exported HTML template)
- **Secondary**: Google Sheet with RSVP tracking (optional)
- **Intermediate**: HTML template in `.tmp/` for review

## Success Metrics
- All invites sent/exported successfully
- Clear RSVP deadline
- Excited responses from friends
- RSVP tracking mechanism in place
