import os


SCREENSHOT_DIR = "screenshots"


def setup_screenshot_directory():
    """Create screenshot directory if it doesn't exist"""
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)
        print(f"[INFO] Created directory: {SCREENSHOT_DIR}")


setup_screenshot_directory()
