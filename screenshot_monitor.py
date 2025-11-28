"""
An automated screenshot monitor that:

- Captures screenshots of the entire screen
- Automatically takes screenshots at 30-minute intervals
- Attaches each screenshot to an email and sends it to a specified address
- Runs continuously in the background with time-based scheduling
- Displays status messages for each screenshot and email sent
"""

import smtplib
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email import encoders
from dotenv import load_dotenv
import pyautogui
from datetime import datetime
import schedule
import time
import os


SCREENSHOT_DIR = "screenshots"
INTERVAL_MINUTES = 30  # half-hourly (60 for hourly)


def load_credentials():
    """
    Load email credentials and recipient address from environment variables
    :return:
        tuple[str, str, str]: A tuple containing (email_address, email_password, recipient_email)
    """
    load_dotenv()
    email_address = os.getenv("EMAIL_ADDRESS")
    email_password = os.getenv("EMAIL_PASSWORD")
    recipient_email = os.getenv("RECIPIENT_EMAIL")
    if not email_address or not email_password or not recipient_email:
        raise ValueError("Missing credentials in environment variables.")
    return email_address, email_password, recipient_email


def setup_screenshot_directory():
    """
    Ensure the screenshot directory exists.
    """

    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)
        print(f"[INFO] Created directory: {SCREENSHOT_DIR}")


def current_timestamp_file():
    """
    Timestamp helper function
    :return:
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def current_timestamp_human():
    """
    Timestamp helper function for locale
    :return:
    """
    return datetime.now().strftime("%d-%m-%Y %H:%M:%S")


def capture_screenshot():
    """
    Capture a screenshot and save it with timestamp
    :returns: The full file path of the saved screenshot
    """
    try:
        timestamp = current_timestamp_file()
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
    """
    Create and authenticate an SMTP connection to Gmail
    :param email_address: Sender email address
    :param email_password: App password
    :return: smtplib.SMTP
    """
    smtp = smtplib.SMTP('smtp.gmail.com', 587)
    smtp.starttls()
    smtp.login(email_address, email_password)
    return smtp


def create_content(screenshot_path, email_address, recipient_email):
    """
    Build the email message with a screenshot attachment.
    :param screenshot_path: Full file path to the screenshot file
    :param email_address: Sender email address
    :param recipient_email: Recipient email address
    :return:
        tuple - msg: The constructed email message object
              - filename: The screenshot file name
    """
    try:
        msg = MIMEMultipart()
        msg['From'] = email_address
        msg['To'] = recipient_email
        timestamp_human = current_timestamp_human()
        msg['Subject'] = f"Screenshot Monitor - {timestamp_human}"

        # Email body
        message = f"Automated screenshot captured at {timestamp_human}"
        msg.attach(MIMEText(message, 'plain'))

        # Attach screenshot
        # filepath = screenshot
        filename = os.path.basename(screenshot_path)
        with open(screenshot_path, 'rb') as attachment:
            part = MIMEBase('image', 'png')
            part.set_payload(attachment.read())
            encoders.encode_base64(part)  # Encode in base64
            part.add_header('Content-Disposition', f'attachment; filename={filename}')
            msg.attach(part)
        return msg, filename
    except Exception as e:
        print(f"[ERROR] Failed to create email content: {str(e)}")
        return None, None


def take_screenshot_and_send():
    """
    Capture a screenshot, send it by email, and cleanup the file.
    :return:
    """
    setup_screenshot_directory()
    screenshot = capture_screenshot()
    if not screenshot:
        return

    email_address, email_password, recipient_email = load_credentials()
    msg, filename = create_content(screenshot, email_address, recipient_email)
    if msg is None:
        return
    
    # Send email using Gmail SMTP
    smtp = login_to_email(email_address, email_password)

    try:
        smtp.send_message(msg)
        print(f"[SUCCESS] Email sent to {recipient_email} with screenshot: {filename}")
        # Delete screenshot after successful email send
        os.remove(screenshot)
        print(f"[INFO] Deleted local screenshot: {filename}")
    except Exception as e:
        print(f"[ERROR] Email sending failed: {str(e)}")
    finally:
        smtp.quit()


def main():
    """
    Main loop, schedular: Start the hourly screenshot monitor scheduler.
    :return:
    """
    # Run once immediately
    try:
        take_screenshot_and_send()

        # Schedule to run every hour
        schedule.every(INTERVAL_MINUTES).minutes.do(take_screenshot_and_send)
        print(f"[INFO] Scheduler started. Taking screenshot every {INTERVAL_MINUTES} minutes...")
        while True:
            schedule.run_pending()
            time.sleep(1)
    except Exception as e:
        print(f"[ERROR] Scheduler run failed: {str(e)}")
    except KeyboardInterrupt:
        print("\n[INFO] Exiting Screenshot Monitor")



if __name__ == "__main__":
    main()