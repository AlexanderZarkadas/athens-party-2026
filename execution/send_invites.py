#!/usr/bin/env python3
"""
Email sending workflow for Greece summer party invites.
Sends personalized HTML emails with the invite and website link.
"""

import os
import smtplib
import csv
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()


def load_guest_list(filepath: str) -> list:
    """
    Load guest list from CSV or JSON file.
    
    CSV format: name,email,first_name
    JSON format: [{"name": "Full Name", "email": "email@example.com", "first_name": "First"}]
    
    Args:
        filepath: Path to guest list file
        
    Returns:
        List of guest dictionaries with name, email, and first_name
    """
    guests = []
    file_ext = Path(filepath).suffix.lower()
    
    if file_ext == '.csv':
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                guests.append({
                    'name': row['name'],
                    'email': row['email'],
                    'first_name': row.get('first_name', row['name'].split()[0])
                })
    elif file_ext == '.json':
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            for guest in data:
                guests.append({
                    'name': guest['name'],
                    'email': guest['email'],
                    'first_name': guest.get('first_name', guest['name'].split()[0])
                })
    else:
        raise ValueError(f"Unsupported file format: {file_ext}. Use .csv or .json")
    
    return guests


def load_invite_html(filepath: str) -> str:
    """Load the HTML invite template."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


def personalize_email(html_template: str, guest: dict, website_url: str = None) -> str:
    """
    Personalize the email template for a specific guest.
    
    Args:
        html_template: HTML invite template
        guest: Guest dictionary with name, email, first_name
        website_url: URL to the event website (optional)
        
    Returns:
        Personalized HTML email
    """
    # Replace placeholders
    personalized = html_template.replace('{{first_name}}', guest['first_name'])
    personalized = personalized.replace('{{full_name}}', guest['name'])
    
    # Add website link if provided
    if website_url:
        personalized = personalized.replace('{{website_url}}', website_url)
    
    return personalized


def send_email(
    to_email: str,
    to_name: str,
    subject: str,
    html_content: str,
    from_email: str = None,
    from_name: str = None,
    smtp_server: str = None,
    smtp_port: int = None,
    smtp_password: str = None,
    dry_run: bool = False
) -> bool:
    """
    Send an HTML email via SMTP.
    
    Args:
        to_email: Recipient email address
        to_name: Recipient name
        subject: Email subject line
        html_content: HTML email body
        from_email: Sender email (defaults to SENDER_EMAIL env var)
        from_name: Sender name (defaults to SENDER_NAME env var)
        smtp_server: SMTP server (defaults to SMTP_SERVER env var)
        smtp_port: SMTP port (defaults to SMTP_PORT env var or 587)
        smtp_password: SMTP password (defaults to SMTP_PASSWORD env var)
        dry_run: If True, don't actually send, just print what would be sent
        
    Returns:
        True if email sent successfully, False otherwise
    """
    # Get credentials from environment if not provided
    from_email = from_email or os.getenv('SENDER_EMAIL')
    from_name = from_name or os.getenv('SENDER_NAME', 'Uncle Alex')
    smtp_server = smtp_server or os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = smtp_port or int(os.getenv('SMTP_PORT', '587'))
    smtp_password = smtp_password or os.getenv('SMTP_PASSWORD')
    
    if not from_email or not smtp_password:
        raise ValueError("Missing SENDER_EMAIL or SMTP_PASSWORD in environment variables")
    
    # Create message
    msg = MIMEMultipart('alternative')
    msg['Subject'] = subject
    msg['From'] = f"{from_name} <{from_email}>"
    msg['To'] = f"{to_name} <{to_email}>"
    
    # Attach HTML content
    html_part = MIMEText(html_content, 'html')
    msg.attach(html_part)
    
    if dry_run:
        print(f"\n{'='*60}")
        print(f"DRY RUN - Would send email to: {to_name} <{to_email}>")
        print(f"Subject: {subject}")
        print(f"From: {from_name} <{from_email}>")
        print(f"{'='*60}\n")
        return True
    
    try:
        # Connect to SMTP server
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(from_email, smtp_password)
            server.send_message(msg)
        
        print(f"✓ Email sent successfully to {to_name} ({to_email})")
        return True
        
    except Exception as e:
        print(f"✗ Failed to send email to {to_name} ({to_email}): {str(e)}")
        return False


def send_batch_invites(
    guest_list_path: str,
    invite_html_path: str,
    website_url: str = None,
    subject: str = "You're Invited: Summer in Athens 2026",
    dry_run: bool = True,
    delay_seconds: int = 2
) -> dict:
    """
    Send invites to all guests in the list.
    
    Args:
        guest_list_path: Path to CSV or JSON file with guest list
        invite_html_path: Path to HTML invite template
        website_url: URL to the event website
        subject: Email subject line
        dry_run: If True, don't actually send emails
        delay_seconds: Seconds to wait between sends (to avoid rate limiting)
        
    Returns:
        Dictionary with success/failure statistics
    """
    import time
    
    # Load data
    guests = load_guest_list(guest_list_path)
    html_template = load_invite_html(invite_html_path)
    
    print(f"\nLoaded {len(guests)} guests from {guest_list_path}")
    print(f"Subject: {subject}")
    if dry_run:
        print("\n⚠️  DRY RUN MODE - No emails will be sent\n")
    else:
        print(f"\n📧 Sending emails with {delay_seconds}s delay between sends...\n")
    
    results = {
        'total': len(guests),
        'sent': 0,
        'failed': 0,
        'failed_emails': []
    }
    
    for i, guest in enumerate(guests, 1):
        print(f"[{i}/{len(guests)}] Processing {guest['name']}...")
        
        # Personalize email
        personalized_html = personalize_email(html_template, guest, website_url)
        
        # Send email
        success = send_email(
            to_email=guest['email'],
            to_name=guest['name'],
            subject=subject,
            html_content=personalized_html,
            dry_run=dry_run
        )
        
        if success:
            results['sent'] += 1
        else:
            results['failed'] += 1
            results['failed_emails'].append(guest['email'])
        
        # Delay between sends (except for last email)
        if i < len(guests) and not dry_run:
            time.sleep(delay_seconds)
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"SUMMARY")
    print(f"{'='*60}")
    print(f"Total guests: {results['total']}")
    print(f"Successfully sent: {results['sent']}")
    print(f"Failed: {results['failed']}")
    
    if results['failed_emails']:
        print(f"\nFailed emails:")
        for email in results['failed_emails']:
            print(f"  - {email}")
    
    print(f"{'='*60}\n")
    
    return results


def create_sample_guest_list(filepath: str = 'data/guest_list_sample.csv'):
    """Create a sample guest list CSV file for reference."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['name', 'email', 'first_name'])
        writer.writerow(['John Smith', 'john.smith@example.com', 'John'])
        writer.writerow(['Maria Garcia', 'maria.garcia@example.com', 'Maria'])
        writer.writerow(['Alex Johnson', 'alex.johnson@example.com', 'Alex'])
    
    print(f"✓ Sample guest list created: {filepath}")
    print("Edit this file with your actual guest list before sending invites.")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Send Greece party email invites')
    parser.add_argument('--guest-list', type=str, help='Path to guest list CSV/JSON file')
    parser.add_argument('--invite-html', type=str, 
                       default='.tmp/greece_invite.html',
                       help='Path to HTML invite template')
    parser.add_argument('--website-url', type=str, 
                       help='URL to event website')
    parser.add_argument('--subject', type=str,
                       default="You're Invited: Summer in Athens 2026",
                       help='Email subject line')
    parser.add_argument('--send', action='store_true',
                       help='Actually send emails (default is dry-run)')
    parser.add_argument('--delay', type=int, default=2,
                       help='Seconds to wait between sends (default: 2)')
    parser.add_argument('--create-sample', action='store_true',
                       help='Create a sample guest list file')
    
    args = parser.parse_args()
    
    if args.create_sample:
        create_sample_guest_list()
    elif args.guest_list:
        send_batch_invites(
            guest_list_path=args.guest_list,
            invite_html_path=args.invite_html,
            website_url=args.website_url,
            subject=args.subject,
            dry_run=not args.send,
            delay_seconds=args.delay
        )
    else:
        parser.print_help()
        print("\nExamples:")
        print("  # Create sample guest list:")
        print("  python execution/send_invites.py --create-sample")
        print("\n  # Dry run (preview without sending):")
        print("  python execution/send_invites.py --guest-list data/guests.csv --website-url https://yoursite.github.io/athens2026")
        print("\n  # Actually send emails:")
        print("  python execution/send_invites.py --guest-list data/guests.csv --website-url https://yoursite.github.io/athens2026 --send")
