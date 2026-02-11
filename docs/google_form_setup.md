# Google Form Setup for RSVP

## Step 1: Create the Google Form

1. Go to [Google Forms](https://forms.google.com)
2. Click **+ Blank** to create a new form
3. Title it: "Athens Summer Party 2026 - RSVP"

## Step 2: Add Questions

Add the following questions to your form:

### Question 1: Name
- **Type:** Short answer
- **Question:** "Your Full Name"
- **Required:** Yes

### Question 2: Email
- **Type:** Short answer  
- **Question:** "Email Address"
- **Required:** Yes
- **Validation:** Response validation → Text → Email

### Question 3: Attendance
- **Type:** Multiple choice
- **Question:** "Will you be attending?"
- **Options:**
  - Yes, I'll be there!
  - Sorry, I can't make it
- **Required:** Yes

### Question 4: Guest Count (Conditional)
- **Type:** Multiple choice
- **Question:** "How many guests will you bring? (including yourself)"
- **Options:**
  - Just me (1 person)
  - 2 people
  - 3 people
  - 4 people
  - More (please specify in comments)
- **Required:** Yes
- **Show if:** "Will you be attending?" is "Yes, I'll be there!"

### Question 5: Dietary Restrictions
- **Type:** Checkboxes
- **Question:** "Do you have any dietary restrictions?"
- **Options:**
  - Vegetarian
  - Vegan
  - Gluten-free
  - Dairy-free
  - Nut allergy
  - Other (please specify in comments)
  - No restrictions
- **Required:** No
- **Show if:** "Will you be attending?" is "Yes, I'll be there!"

### Question 6: Comments
- **Type:** Paragraph
- **Question:** "Any questions or special requests?"
- **Required:** No

## Step 3: Configure Form Settings

1. Click the **Settings** gear icon (top right)
2. Under **General:**
   - ✓ Check "Limit to 1 response" (requires sign-in)
   - ✓ Check "Collect email addresses"
3. Under **Presentation:**
   - ✓ Check "Show progress bar"
   - Set confirmation message: "Thank you! We can't wait to celebrate with you in Athens!"
4. Click **Save**

## Step 4: Link Form to Google Sheet

1. Click the **Responses** tab in your form
2. Click the green **Sheets** icon (Create Spreadsheet)
3. Choose "Create a new spreadsheet"
4. Name it: "Athens Party RSVP Responses 2026"
5. Click **Create**

This will automatically populate a Google Sheet with all responses.

## Step 5: Get Embed Code

1. Click the **Send** button (top right)
2. Click the **< >** (Embed HTML) icon
3. Adjust width and height:
   - Width: 640
   - Height: 900
4. Click **Copy**

## Step 6: Embed in Website

1. Open `website/index.html`
2. Find the RSVP section (search for "Google Form will be embedded here")
3. Replace the placeholder div with the iframe code you copied
4. Save the file

Example:
```html
<div class="form-container">
    <iframe 
        src="https://docs.google.com/forms/d/e/YOUR_FORM_ID/viewform?embedded=true" 
        width="640" 
        height="900" 
        frameborder="0" 
        marginheight="0" 
        marginwidth="0">
        Loading…
    </iframe>
</div>
```

## Step 7: Test the Form

1. Open `website/index.html` in your browser
2. Scroll to the RSVP section
3. Fill out the form with test data
4. Check your Google Sheet to verify the response was recorded

## Optional: Set up Email Notifications

1. Open the Google Sheet with responses
2. Go to **Tools** → **Notification rules**
3. Set up notifications for "Any changes are made"
4. Click **Save**

Now you'll get an email every time someone RSVPs!

## Form URL for Direct Sharing

The form also has a standalone URL you can share:
- Click **Send** → Link icon
- Copy the URL (e.g., `https://forms.gle/xxxxx`)
- You can share this link directly or include it in emails as a backup
