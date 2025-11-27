import pyautogui
from datetime import datetime
import os


SCREENSHOT_DIR = "screenshots"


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


setup_screenshot_directory()
capture_screenshot()
