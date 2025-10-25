import threading
import time
import pyautogui
from gui import MainGUI

def run_gui_and_screenshot():
    """Starts the GUI, waits for it to appear, and takes a screenshot."""
    app = MainGUI()

    def screenshot_task():
        time.sleep(2) # Wait for the GUI to fully render
        screenshot = pyautogui.screenshot()
        screenshot.save("jules-scratch/verification/verification.png")
        app.quit()

    # Run the screenshot task in a separate thread
    screenshot_thread = threading.Thread(target=screenshot_task)
    screenshot_thread.start()

    app.mainloop()


if __name__ == "__main__":
    run_gui_and_screenshot()
