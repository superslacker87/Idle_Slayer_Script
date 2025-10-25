import pyautogui
import pyscreeze
import time
import threading
from common import search_pixel_in_region

# Global flag for the shooting thread
shooting = False

def shoot():
    """Continuously sends 'Up' key presses while shooting is True."""
    while shooting:
        pyautogui.press('up')
        time.sleep(0.05)

def boss_fight_victor(log_f):
    log_f("Start of BossFight Victor")

    # Wait for the boss fight to load by checking for a specific pixel color
    while not pyscreeze.pixelMatchesColor(653, 222, (255, 243, 143), tolerance=10):
        time.sleep(0.5)

    boss_battle_victor(log_f)

def boss_battle_victor(log_f):
    global shooting
    shooting = True
    shoot_thread = threading.Thread(target=shoot)
    shoot_thread.start()

    time.sleep(5)

    first_stage = True
    end_boss_timer = time.time()

    while time.time() - end_boss_timer < 200: # 200-second timeout
        if not first_stage:
            # Check for flame attack using the corrected pixel search function
            if search_pixel_in_region(region=(1072, 150, 1, 338), color=(255, 255, 255)):
                flame_attack_victor()

        # Check for normal attack
        pos = search_pixel_in_region(region=(919, 292, 1, 160), color=(255, 255, 255))
        if pos:
            shooting = False
            # Wait for thread to finish if it's alive
            if shoot_thread.is_alive():
                shoot_thread.join()
            normal_attack_victor(pos)
            # Restart shooting after attack
            shooting = True
            shoot_thread = threading.Thread(target=shoot)
            shoot_thread.start()

        # Check for win condition
        if pyscreeze.pixelMatchesColor(835, 477, (253, 49, 105), tolerance=10):
            shooting = False
            if shoot_thread.is_alive():
                shoot_thread.join()
            time.sleep(0.5)
            pyautogui.click(615, 563)
            log_f("Victor Won")
            return

        if first_stage and pyscreeze.pixelMatchesColor(272, 130, (174, 108, 55), tolerance=10):
            log_f("Victor Stage 2")
            first_stage = False
            shooting = False # Stop shooting during dialog
            if shoot_thread.is_alive():
                shoot_thread.join()
            # Wait for dialog to disappear
            while pyscreeze.pixelMatchesColor(272, 130, (174, 108, 55), tolerance=10):
                time.sleep(0.05)
            time.sleep(4)


    shooting = False
    if shoot_thread.is_alive():
        shoot_thread.join()
    log_f("Victor Lost (Timeout)")


def normal_attack_victor(pos):
    # The 'pos' returned by search_pixel_in_region contains absolute coordinates
    if pos[1] > 370: # y-coordinate
        down_attack_victor()
    else:
        upper_attack_victor()

def flame_attack_victor():
    time.sleep(0.35)
    pyautogui.press('up', presses=18, interval=0.01)

def down_attack_victor():
    time.sleep(0.2)
    pyautogui.press('up', presses=18, interval=0.01)


def upper_attack_victor():
    time.sleep(0.73)
    pyautogui.press('up', presses=15, interval=0.01)
