import smtplib
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email import encoders
from dotenv import load_dotenv
import pyautogui
from datetime import datetime
import os


SCREENSHOT_DIR = "screenshots"


def load_credentials():
    load_dotenv()
    email_address = os.getenv("EMAIL_ADDRESS")
    email_password = os.getenv("EMAIL_PASSWORD")
    recipient_email = os.getenv("RECIPIENT_EMAIL")
    if not email_address or not email_password or not recipient_email:
        raise ValueError("Missing credentials in environment variables.")
    return email_address, email_password, recipient_email


def setup_screenshot_directory():
    """Create screenshot directory if it doesn't exist"""
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)
        print(f"[INFO] Created directory: {SCREENSHOT_DIR}")


def capture_screenshot():
    """Capture a screenshot and save it with timestamp"""
    try:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(SCREENSHOT_DIR, filename)

        # Capture screenshot
        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)

        print(f"[SUCCESS] Screenshot captured {filename}")
        return filepath
    except Exception as e:
        print(f"[ERROR] Failed to capture screenshot: {str(e)}")
        return None


def login_to_email(email_address, email_password):
    smtp = smtplib.SMTP('smtp.gmail.com', 587)
    smtp.starttls()
    smtp.login(email_address, email_password)
    return smtp


def create_content(screenshot_path):
    try:
        msg = MIMEMultipart()
        msg['From'] = email_address
        msg['To'] = recipient_email
        msg['Subject'] = f"Screenshot Monitor - {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}"

        # Email body
        message = f"Automated screenshot captured at {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}"
        msg.attach(MIMEText(message, 'plain'))

        # Attach screenshot
        filepath = screenshot
        filename = os.path.basename(filepath)
        with open(filepath, 'rb') as attachment:
            part = MIMEBase('image', 'png')
            part.set_payload(attachment.read())
            encoders.encode_base64(part)  # Encode in base64
            part.add_header('Content-Disposition', f'attachment; filename={filename}')
            msg.attach(part)
        return msg, screenshot_path, filename
    except Exception as e:
        print(f"[ERROR] Failed to create email content: {str(e)}")
        return []


setup_screenshot_directory()
screenshot = capture_screenshot()
email_address, email_password, recipient_email = load_credentials()
msg, filepath, filename = create_content(screenshot)

# Send email using Gmail SMTP
smtp = login_to_email(email_address, email_password)

try:
    smtp.send_message(msg)
    print(f"[SUCCESS] Email sent to {recipient_email} with screenshot: {filename}")
    # Delete screenshot after successful email send
    os.remove(filepath)
    print(f"[INFO] Deleted local screenshot: {filename}")
except Exception as e:
    print(f"[ERROR] Email sending failed: {str(e)}")
finally:
    smtp.quit()
