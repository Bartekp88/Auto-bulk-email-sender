# Multi Email Sender

A Python program to send emails to multiple recipients efficiently. Supports up to ~1000+ emails per session.

## Features

✓ Send emails to multiple recipients from your Gmail account  
✓ Configurable delay between emails to avoid rate limiting  
✓ Progress bar showing email sending status  
✓ Error handling with detailed failure reports  
✓ Supports up to 1000+ emails  
✓ Easy configuration via JSON file  

## Setup Instructions

### 1. Install Python
Download and install Python 3.7+ from https://www.python.org/

### 2. Gmail Configuration (Important!)

If using Gmail, you need to use an **App Password** instead of your regular password:

#### Step-by-Step Guide:

1. Go to https://myaccount.google.com/
2. Click **"Security"** in the left sidebar
3. Look for **"How you sign in to Google"** section
4. Check if **"2-Step Verification"** shows "Status: On"
   - **If it's OFF:** Click to enable 2-Step Verification first, then come back here
   - **If it's ON:** Go to step 5
5. Scroll down to find **"App passwords"** (only appears if 2FA is enabled)
6. Click **"App passwords"**
7. Select **"Mail"** from first dropdown and **"Windows"** from second dropdown
8. Click **"Generate"**
9. Copy the 16-character password that appears

**Important:** Use this 16-character app password, NOT your Gmail password!

#### Can't Find "App passwords"?

**Most common fix:** 2-Step Verification needs to be enabled first
- Go to https://myaccount.google.com/security
- Find "2-Step Verification" 
- If it says "Off" → Click it and complete the setup
- After enabling, "App passwords" will appear below it

**Still not working?**
1. Logout completely from Gmail
2. Close browser completely
3. Reopen browser
4. Go to https://myaccount.google.com/ and sign in again
5. Go to Security
6. Verify 2-Step Verification shows "On"
7. Scroll down for "App passwords"

### 3. Configuration

1. Copy `config_example.json` to `config.json`:
   ```
   copy config_example.json config.json
   ```

2. Edit `config.json` with your details:
   ```json
   {
       "sender_email": "your_email@gmail.com",
       "sender_password": "your_16_char_app_password",
       "smtp_server": "smtp.gmail.com",
       "smtp_port": 587,
       "emails_file": "emails.txt",
       "delay_between_emails": 2
   }
   ```

### 4. Prepare Email List

Edit `emails.txt` and add one email address per line:
```
user1@example.com
user2@example.com
user3@example.com
...
```

You can add up to 1000+ emails.

### 5. Run the Program

```
python email_sender.py
```

The program will:
1. Load your configuration
2. Load the email list
3. Ask you for an email subject
4. Ask you for the message body (type "END" when done)
5. Show you a confirmation of what will be sent
6. Send emails with a delay between each one

## Settings Explanation

- **sender_email**: Your Gmail address
- **sender_password**: Your 16-character app password (NOT your Gmail password)
- **smtp_server**: "smtp.gmail.com" for Gmail, or another SMTP server
- **smtp_port**: 587 for Gmail
- **emails_file**: Path to file containing email addresses (one per line)
- **delay_between_emails**: Delay in seconds between each email (2-3 seconds recommended to avoid rate limiting)

## Rate Limiting

Gmail allows roughly:
- 300 emails per minute from regular accounts
- With a 2-second delay: ~30 emails per minute = safe rate
- For 1000 emails: ~33-34 minutes sending time

The program automatically delays between emails to stay within safe limits.

## Troubleshooting

**"Authentication failed" error:**
- Make sure you're using the 16-character app password, not your Gmail password
- Verify 2-Step Verification is enabled
- Check that App Passwords are enabled for Mail

**"Email address appears to be invalid" error:**
- Check that your config.json has valid email addresses
- Make sure emails.txt has one email per line with no extra spaces

**"SMTPServerDisconnected" error:**
- Your internet connection was lost
- Gmail rejected too many emails too quickly (increase delay)
- Increase the `delay_between_emails` value in config.json

## Other Email Providers

**Outlook/Hotmail:**
```json
{
    "smtp_server": "smtp-mail.outlook.com",
    "smtp_port": 587
}
```

**Yahoo Mail:**
```json
{
    "smtp_server": "smtp.mail.yahoo.com",
    "smtp_port": 587
}
```

**Custom SMTP Server:**
Update the config with your provider's SMTP details.

## Limits & Safety

- Designed for up to 1000+ emails per session
- Recommended delay: 2-3 seconds between emails
- Each session is independent
- Failed emails are logged and reported
- Program asks for confirmation before sending

## Notes

- Keep your app password secure - don't share config.json
- For large lists (500+), expect 15-45 minutes to complete
- The program will show detailed progress with a progress bar
- All failed emails are reported at the end with error reasons
