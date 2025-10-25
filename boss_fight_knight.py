import pyautogui
import pyscreeze
import time
from common import search_pixel_in_region

def boss_fight_knight(log_f):
    log_f("Start of BossFight Knight")

    # Wait for the boss fight to load by checking for a specific pixel color
    while not pyscreeze.pixelMatchesColor(653, 222, (255, 243, 143), tolerance=10):
        time.sleep(0.5)

    boss_battle_knight(log_f)

def boss_battle_knight(log_f):
    first_stage = True
    dash_attack = False
    attack_timer = time.time()
    end_boss_timer = time.time()

    for _ in range(9):
        shoot_knight()

    while time.time() - end_boss_timer < 200: # 200-second timeout
        if time.time() - attack_timer > 1.8:
            # Corrected pixel search for range attack
            pos = search_pixel_in_region(region=(900, 150, 1, 193), color=(44, 44, 44))
            if pos:
                attack_timer = time.time()
                range_attack_knight(pos)
                continue

            # Corrected pixel search for close attack (checking for two possible colors)
            pos = search_pixel_in_region(region=(445, 210, 1, 177), color=(175, 153, 103)) or \
                  search_pixel_in_region(region=(445, 210, 1, 177), color=(215, 204, 179))
            if pos:
                attack_timer = time.time()
                close_attack_knight(pos, dash_attack)
                continue

        if first_stage and pyscreeze.pixelMatchesColor(267, 130, (245, 183, 132), tolerance=10):
            log_f("Knight Stage 2")
            while pyscreeze.pixelMatchesColor(267, 130, (245, 183, 132), tolerance=10):
                pyautogui.click(1020, 420)
                time.sleep(0.1)
            first_stage = False
            dash_attack = True

        if pyscreeze.pixelMatchesColor(535, 75, (0, 0, 0), tolerance=10):
            log_f("Knight Dark stage")
            dark_stage_timer = time.time()
            while time.time() - dark_stage_timer < 30:
                pyautogui.click(1000, 328)
                if pyscreeze.pixelMatchesColor(835, 477, (253, 49, 105), tolerance=10):
                    time.sleep(0.5)
                    pyautogui.click(615, 563)
                    log_f("Knight Won")
                    return
            log_f("Knight Lost")
            return

    log_f("Knight Lost (Timeout)")


def close_attack_knight(pos, dash_attack):
    time.sleep(0.7)
    # The 'pos' returned by search_pixel_in_region contains absolute coordinates
    if pos[1] > 283: # y-coordinate
        down_attack_knight()
    else:
        upper_attack_knight()

    if dash_attack:
        time.sleep(0.5)
        pyautogui.press('up')

    pyautogui.press('up', presses=30, interval=0.01)


def range_attack_knight(pos):
    time.sleep(0.15)
    # The 'pos' returned by search_pixel_in_region contains absolute coordinates
    if pos[1] > 240: # y-coordinate
        down_attack_knight()
    else:
        upper_attack_knight()
    pyautogui.press('up', presses=25, interval=0.01)

def down_attack_knight():
    pyautogui.press('up')

def upper_attack_knight():
    time.sleep(0.73)

def shoot_knight():
    time.sleep(0.2)
    pyautogui.press('up')
    time.sleep(0.3)
    pyautogui.press('up', presses=14, interval=0.005)
