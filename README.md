# Automated Screenshot Monitor

Automated Screenshot Monitor is a small Python tool that captures screenshots at fixed time intervals and sends them to your email inbox as attachments.

It is useful for simple activity tracking, personal logging, or monitoring a remote desktop.

---

## Features

- Captures full-screen screenshots using `pyautogui`
- Runs automatically every *N* minutes (default: 30 minutes)
- Sends each screenshot as an email attachment using SMTP
- Uses environment variables for email credentials
- Cleans up local screenshot files after sending
- Prints status messages for each action (capture, send, delete)

---

## How it works

1. The app loads email credentials and recipient address from a `.env` file.
2. It ensures that a `screenshots/` directory exists.
3. Every `INTERVAL_MINUTES` (default: 30), it:
   - Captures a full-screen screenshot
   - Saves it with a timestamped file name
   - Builds an email with the screenshot attached
   - Sends the email via Gmail SMTP
   - Deletes the local screenshot file after a successful send
4. A scheduler loop keeps the script running in the background.

---

## Requirements

- Python 3.9+ (recommended)
- A Gmail account (or another SMTP provider with matching settings)
- The following Python packages:
  - `pyautogui`
  - `python-dotenv`
  - `schedule`

---

## Installation
### Clone the repository
```bash
    git clone https://github.com/vinodvv/screenshot-monitor.git
    cd screenshot-monitor
```
### Install dependencies
```bash
    pip install -r requirements.txt
```
### Or
```bash
    pip install pyautogui python-dotenv schedule
```

---

## Environment variables

Create a `.env` file in the project root with:

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
RECIPIENT_EMAIL=recipient@example.com

Notes:

- For Gmail, use an **App Password** if you have 2FA enabled.
- Never commit your `.env` file to Git. Add it to `.gitignore`.

---

## Usage

From the project root:
```bash
    python screenshot_monitor.py
```

(The main script name should match your file, e.g. `screenshot_monitor.py`.)

The script will:

- Run once immediately
- Then schedule a job every `INTERVAL_MINUTES`
- Print messages to the console, such as:
  - `[SUCCESS] Screenshot captured ...`
  - `[SUCCESS] Email sent to ...`
  - `[INFO] Deleted local screenshot: ...`

To change the interval, edit:

INTERVAL_MINUTES = 30 # half-hourly (60 for hourly)

---

## Running in the background

You can run this script in the background using:

- **Windows**: Task Scheduler
- **Linux/macOS**: `nohup`, `systemd` service, or `cron` + virtualenv

This repository currently provides the core script only.  
You can extend it with service configs or a simple CLI interface.

---

## Roadmap / Ideas

- CLI options (interval, output directory, email subject prefix)
- Support for multiple recipients
- Config file (e.g. `config.toml` or `yaml`) instead of editing the script
- Basic desktop tray icon or GUI
- Simple web dashboard to view captured screenshots metadata

---

## Disclaimer

Use this tool responsibly and only on systems and screens you have permission to monitor.  
Make sure you follow all relevant privacy, legal, and workplace policies.

---

## License

This project is licensed under the MIT License.  
See the [LICENSE](LICENSE) file for details.
