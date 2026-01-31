import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path
import json

class EmailSender:
    def __init__(self, sender_email, sender_password, smtp_server="smtp.gmail.com", smtp_port=587):
        """
        Initialize email sender
        Args:
            sender_email: Your email address
            sender_password: Your email password or app password
            smtp_server: SMTP server address (default: Gmail)
            smtp_port: SMTP port (default: 587)
        """
        self.sender_email = sender_email
        self.sender_password = sender_password
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.sent_count = 0
        self.failed_count = 0
        self.failed_emails = []

    def send_emails(self, recipient_emails, subject, message_body, delay=2):
        """
        Send emails to multiple recipients
        Args:
            recipient_emails: List of email addresses
            subject: Email subject
            message_body: Email body/message
            delay: Delay between emails in seconds (default: 2s)
        """
        total = len(recipient_emails)
        print(f"\n{'='*60}")
        print(f"Starting to send {total} emails...")
        print(f"Delay between emails: {delay} second(s)")
        print(f"{'='*60}\n")

        try:
            # Connect to SMTP server with timeout
            print(f"Connecting to {self.smtp_server}...")
            server = smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=10)
            print("Starting TLS...")
            server.starttls()
            print("Logging in...")
            server.login(self.sender_email, self.sender_password)
            print(f"[OK] Successfully connected to {self.smtp_server}")
            print(f"[OK] Authenticated as {self.sender_email}\n")

            for index, recipient in enumerate(recipient_emails, 1):
                try:
                    # Create message
                    msg = MIMEMultipart()
                    msg["From"] = self.sender_email
                    msg["To"] = recipient
                    msg["Subject"] = subject

                    # Add message body
                    msg.attach(MIMEText(message_body, "plain"))

                    # Send email
                    server.send_message(msg)
                    self.sent_count += 1

                    progress_bar = self._create_progress_bar(index, total)
                    print(f"[{progress_bar}] {index}/{total} - [OK] Sent to {recipient}")

                    # Delay to avoid rate limiting
                    if index < total:
                        time.sleep(delay)

                except Exception as e:
                    self.failed_count += 1
                    self.failed_emails.append((recipient, str(e)))
                    progress_bar = self._create_progress_bar(index, total)
                    print(f"[{progress_bar}] {index}/{total} - [FAIL] Failed: {recipient} ({str(e)[:30]})")

            server.quit()
            print(f"\n{'='*60}")
            print("Email sending completed!")
            print(f"[OK] Successfully sent: {self.sent_count}")
            print(f"[FAIL] Failed: {self.failed_count}")
            print(f"{'='*60}\n")

            if self.failed_emails:
                print("Failed emails:")
                for email, error in self.failed_emails:
                    print(f"  - {email}: {error}")
                print()

            return self.sent_count, self.failed_count

        except smtplib.SMTPAuthenticationError:
            print("✗ Authentication failed! Check your email and password.")
            return 0, total
        except smtplib.SMTPException as e:
            print(f"✗ SMTP error: {e}")
            return self.sent_count, self.failed_count
        except Exception as e:
            print(f"✗ Error: {e}")
            return self.sent_count, self.failed_count

    @staticmethod
    def _create_progress_bar(current, total, width=30):
        """Create a simple progress bar"""
        percent = current / total
        filled = int(width * percent)
        bar = "█" * filled + "░" * (width - filled)
        return bar

    @staticmethod
    def load_emails_from_file(file_path):
        """Load email list from file (one email per line)"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                emails = [line.strip() for line in f if line.strip()]
            return emails
        except FileNotFoundError:
            print(f"[ERROR] File not found: {file_path}")
            return []
        except Exception as e:
            print(f"[ERROR] Error reading file: {e}")
            return []

    @staticmethod
    def load_config(config_path="config.json"):
        """Load configuration from JSON file"""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"[ERROR] Config file not found: {config_path}")
            return None
        except json.JSONDecodeError:
            print(f"[ERROR] Invalid JSON in config file")
            return None


def main():
    print("\n" + "="*60)
    print("MULTI EMAIL SENDER")
    print("="*60)

    # Load configuration
    config = EmailSender.load_config("config.json")
    if not config:
        print("\n[WARNING] Please create a config.json file first!")
        print("See config_example.json for the format.\n")
        return

    # Get configuration values
    sender_email = config.get("sender_email")
    sender_password = config.get("sender_password")
    smtp_server = config.get("smtp_server", "smtp.gmail.com")
    smtp_port = config.get("smtp_port", 587)
    emails_file = config.get("emails_file", "emails.txt")
    delay = config.get("delay_between_emails", 2)

    if not sender_email or not sender_password:
        print("[ERROR] sender_email and sender_password are required in config.json\n")
        return

    # Load recipient emails
    recipient_emails = EmailSender.load_emails_from_file(emails_file)
    if not recipient_emails:
        print(f"[ERROR] No emails found in {emails_file}\n")
        return

    print(f"\n[OK] Loaded {len(recipient_emails)} email(s) from {emails_file}")

    # Get email subject and message
    print("\nEmail Details:")
    print("-" * 60)
    subject = input("Enter email subject: ").strip()
    if not subject:
        print("[ERROR] Subject cannot be empty!")
        return

    print("\nEnter email message (type 'END' on a new line when done):")
    message_lines = []
    while True:
        line = input()
        if line.upper() == "END":
            break
        message_lines.append(line)

    message_body = "\n".join(message_lines)
    if not message_body:
        print("[ERROR] Message cannot be empty!")
        return

    # Confirm before sending
    print(f"\n{'='*60}")
    print("CONFIRMATION")
    print(f"{'='*60}")
    print(f"From: {sender_email}")
    print(f"Recipients: {len(recipient_emails)} email(s)")
    print(f"Subject: {subject}")
    print(f"Message preview: {message_body[:100]}...")
    print(f"Delay between emails: {delay} second(s)")
    print(f"{'='*60}\n")

    confirmation = input("Do you want to send these emails? (yes/no): ").strip().lower()
    if confirmation not in ["yes", "y"]:
        print("[CANCELLED] Operation cancelled\n")
        return

    # Initialize sender and send emails
    sender = EmailSender(sender_email, sender_password, smtp_server, smtp_port)
    sender.send_emails(recipient_emails, subject, message_body, delay)


if __name__ == "__main__":
    main()
