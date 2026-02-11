#!/usr/bin/env python3
"""
Generate HTML email template for Greece summer party invite.
This is the execution script for the create_greece_invite directive.
"""

import os
import json
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def generate_photo_gallery_section(photos: list, max_photos: int = 12) -> str:
    """Generate HTML for photo gallery section."""
    if not photos or len(photos) == 0:
        return ""
    
    # Filter out HEIC files (not supported in email) and use only with descriptions
    jpg_photos = [p for p in photos if p['filename'].lower().endswith('.jpg') and p['description'].strip()]
    
    if not jpg_photos:
        return ""
    
    # Limit to max_photos to keep email size reasonable
    gallery_photos = jpg_photos[:max_photos]
    
    gallery_html = """
    <div class="gallery-section">
        <div class="photo-stack">
    """
    
    for photo in gallery_photos:
        # Use file:/// URLs for local images (will work in preview)
        # For email, we'd need to convert to web URLs or embed as base64
        caption = photo['description'][:100] if photo['description'] else photo['filename']
        overlay_html = ""
        if caption == "Waiting for Uncle Alex to Join Us":
            overlay_html = "<div class=\"stack-overlay\">August 15 to 31, 2026</div>"
        gallery_html += f"""
            <div class="stack-item">
                <img src="{photo['url']}" alt="{photo['filename']}" class="stack-image">
                {overlay_html}
            </div>
        """
    
    gallery_html += """
        </div>
    </div>
    """
    
    return gallery_html


def generate_invite_html(
    event_title: str,
    event_location: str,
    event_dates: str,
    host_name: str,
    activities: list = None,
    accommodation_info: str = None,
    rsvp_deadline: str = None,
    contact_email: str = None,
    photos: list = None,
    header_image_url: str = None,
    website_url: str = None,
) -> str:
    """
    Generate HTML email template for Greece party invite.
    
    Args:
        event_title: Title of the event
        event_location: Location in Greece
        event_dates: Dates for the event
        host_name: Name of the host/organizer
        activities: List of planned activities
        accommodation_info: Accommodation details
        rsvp_deadline: RSVP deadline date
        contact_email: Email for RSVPs
    
    Returns:
        HTML string for email template
    """
    
    activities_html = ""
    if activities:
        activities_html = "<ul>" + "".join([f"<li>{activity}</li>" for activity in activities]) + "</ul>"
    
    accommodation_html = ""
    if accommodation_info:
        accommodation_html = f"<p><strong>Accommodation:</strong> {accommodation_info}</p>"
    
    gallery_html = ""
    if photos:
        gallery_html = generate_photo_gallery_section(photos)
    
    rsvp_html = ""
    if rsvp_deadline:
        rsvp_html = f"{rsvp_deadline}"
    
    website_button_html = ""
    if website_url:
        website_button_html = f'<p><a href="{website_url}" class="website-button">View Event Details & RSVP</a></p>'
    
    html_template = f"""
    <!DOCTYPE html>
    <html>
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <style>
                body {{
                    font-family: Georgia, 'Times New Roman', serif;
                    background: #000;
                    margin: 0;
                    padding: 0;
                }}
                .invite {{
                    min-height: 900px;
                    padding: 60px 80px 80px 80px;
                    color: #fff;
                    background-image: linear-gradient(rgba(0, 0, 0, 0.45), rgba(0, 0, 0, 0.45)), url({header_image_url});
                    background-size: contain;
                    background-position: top left;
                    background-repeat: no-repeat;
                    background-color: #000;
                    display: flex;
                    flex-direction: column;
                    justify-content: flex-end;
                }}
                h1 {{
                    margin: 0 0 22px 0;
                    font-size: 34px;
                    font-weight: 700;
                    letter-spacing: 0.2px;
                }}
                .intro {{
                    font-size: 22px;
                    line-height: 1.45;
                    margin: 0 0 32px 0;
                    max-width: 720px;
                }}
                .date {{
                    font-size: 22px;
                    margin: 0;
                }}
                .date .underline {{
                    display: inline-block;
                    padding-bottom: 4px;
                    border-bottom: 2px solid #fff;
                }}
                .details {{
                    font-size: 1.2em;
                    line-height: 1.6;
                }}
                .details span {{
                    font-weight: 700;
                }}
                a {{
                    color: #fff;
                    text-decoration: underline;
                }}
                .website-button {{
                    display: inline-block;
                    margin-top: 25px;
                    padding: 12px 30px;
                    background-color: #d4af37;
                    color: #1a1a2e;
                    text-decoration: none;
                    font-size: 16px;
                    font-weight: 600;
                    border-radius: 5px;
                    transition: all 0.3s ease;
                    box-shadow: 0 4px 15px rgba(212, 175, 55, 0.3);
                }}
                .website-button:hover {{
                    background-color: #f0c14b;
                    transform: translateY(-2px);
                    box-shadow: 0 6px 20px rgba(212, 175, 55, 0.4);
                }}
            </style>
        </head>
        <body>
            <div class="invite">
                <h1>Welcome to Our<br>Home in Athens</h1>
                <p class="intro">I would like to invite you to a<br>summer party at our home in Athens. A thank-you to<br>family, your friendship and the generosity of my Uncle.</p>
                <p class="date"><span class="underline">August 30<sup>th</sup> 2026</span></p>
                <div class="details">
                    <p><span>Location:</span> <a href="{event_location}">Marathonodromou 139, Athens 151 25</a></p>
                    <p><span>Host:</span> {host_name}</p>
                    <p><span>RSVP:</span> {rsvp_html}</p>
                    <p><span>Contact:</span> <a href="mailto:{contact_email}">{contact_email}</a></p>
                    {website_button_html}
                </div>
            </div>
        </body>
    </html>
    """
    
    return html_template.strip()


def save_template(html_content: str, filename: str = "greece_invite.html") -> str:
    """Save HTML template to .tmp/ directory."""
    tmp_dir = Path(".tmp")
    tmp_dir.mkdir(exist_ok=True)
    
    filepath = tmp_dir / filename
    filepath.write_text(html_content, encoding='utf-8')
    
    return str(filepath)


if __name__ == "__main__":
    # Example usage - can be called with custom data
    print("Greece Party Invite Generator")
    print("=" * 50)
    
    # Load photos from photo_links.json
    import json
    photos = []
    try:
        with open('photo_links.json', 'r') as f:
            photo_data = json.load(f)
            photos = photo_data.get('photos', [])
        print(f"✓ Loaded {len(photos)} photos from photo_links.json")
    except Exception as e:
        print(f"! Could not load photos: {e}")
    
    # Generate with default/example data
    html = generate_invite_html(
        event_title="Welcome to Our Home in Athens",
        event_location="https://share.google/r2ZZszUeqDTv7haNt",
        event_dates="August 30th 2026",
        host_name="Uncle Alex",
        activities=None,
        accommodation_info=None,,
        website_url="{{website_url}}"  # Placeholder - will be replaced when sending emails
        rsvp_deadline="March 23rd 2026",
        contact_email="alexander.zarkadas@gmail.com",
        photos=photos,
        header_image_url="file:///C:/Users/alexz/OneDrive/Pictures/Greek%20House/Best%20of%20Marathonodromou/Come%20Sit%20with%20Me.jpg"
    )
    
    # Save template
    filepath = save_template(html)
    print(f"✓ Invite template created: {filepath}")
    print(f"✓ File size: {len(html)} characters")
    print(f"✓ Gallery includes {len([p for p in photos if p['filename'].lower().endswith('.jpg') and p['description'].strip()])} photos")
    print("\nTo customize this invite:")
    print("1. Edit the .env file with your event details")
    print("2. Update the HTML generation parameters")
    print("3. Review the generated HTML in .tmp/greece_invite.html")
