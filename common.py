import pyautogui
import pyscreeze
import time

def search_pixel_in_region(region, color, tolerance=10):
    """
    Searches for a pixel with a specific color in a given region.
    :param region: A tuple (left, top, width, height) defining the search area.
    :param color: An RGB tuple of the color to find.
    :param tolerance: The tolerance for color matching.
    :return: A tuple (x, y) of the pixel's coordinates if found, otherwise None.
    """
    try:
        screenshot = pyscreeze.screenshot(region=region)
        width, height = screenshot.size
        for x in range(width):
            for y in range(height):
                pixel_color = screenshot.getpixel((x, y))
                if pyscreeze.colors_match(pixel_color, color, tolerance=tolerance):
                    # Return absolute coordinates
                    return (region[0] + x, region[1] + y)
    except (pyscreeze.PyScreezeException, OSError):
        # OSError can happen if the screen is locked
        return None
    return None


def find_pixel_until_found(region, color, timeout=5, tolerance=10):
    """
    Repeatedly searches for a pixel in a region until it's found or a timeout occurs.
    :param region: A tuple (left, top, width, height) for the search area.
    :param color: An RGB tuple of the color to find.
    :param timeout: How long to search in seconds.
    :return: The (x, y) coordinates of the pixel, or None if not found.
    """
    start_time = time.time()
    while time.time() - start_time < timeout:
        pos = search_pixel_in_region(region, color, tolerance=tolerance)
        if pos:
            return pos
        time.sleep(0.1)
    return None

def cSend(duration_ms, sleep_after_ms):
    """Simulates a key press for a given duration and then sleeps."""
    pyautogui.keyDown('up')
    time.sleep(duration_ms / 1000.0)
    pyautogui.keyUp('up')
    time.sleep(sleep_after_ms / 1000.0)
