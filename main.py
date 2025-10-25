import threading
import time
import pyautogui
import pyscreeze
from gui import MainGUI
import tkinter as tk
from bonus_stage import bonus_stage
from boss_fight_victor import boss_fight_victor
from boss_fight_knight import boss_fight_knight

class IdleSlayerBot:
    def __init__(self, gui):
        self.gui = gui
        self.running = False
        self.paused = False
        self.last_check_time = time.time()

    def start(self):
        self.running = True
        self.gui.start_stop_btn.config(text="Stop", command=self.stop)
        self.bot_thread = threading.Thread(target=self.main_loop)
        self.bot_thread.start()

    def stop(self):
        self.running = False
        self.gui.start_stop_btn.config(text="Start", command=self.start)

    def main_loop(self):
        self.log("Bot started.")
        while self.running:
            if not self.paused:
                try:
                    # Silver box collect
                    if pyscreeze.pixelMatchesColor(650, 36, (202, 151, 0), tolerance=10):
                        self.log("Silver Box Collected")
                        pyautogui.click(644, 49)

                    # Rage when Megahorde
                    if pyscreeze.pixelMatchesColor(385, 280, (20, 12, 28), tolerance=10):
                        self.rage_when_horde()

                    # Claim quests
                    if pyscreeze.pixelMatchesColor(1130, 610, (203, 203, 76), tolerance=10):
                        self.claim_quests()

                    # Collect minions
                    if pyscreeze.pixelMatchesColor(99, 113, (255, 255, 122), tolerance=10):
                        self.collect_minion()

                    # Chest-hunt
                    if pyscreeze.pixelMatchesColor(187, 296, (255, 187, 49), tolerance=10) and \
                       pyscreeze.pixelMatchesColor(187, 303, (246, 143, 55), tolerance=10):
                        self.log("Chesthunt detected. (Logic not implemented)")


                    # Periodic checks (every 5 seconds)
                    if time.time() - self.last_check_time > 5:
                        self.last_check_time = time.time()

                        # Bonus stage
                        if pyscreeze.pixelMatchesColor(660, 254, (255, 231, 55), tolerance=10) and \
                           pyscreeze.pixelMatchesColor(638, 236, (255, 187, 49), tolerance=10):
                            bonus_stage(self.log, self.gui.minigames_vars["skip_bonus_stage"].get())

                        # Boss Fight
                        if pyscreeze.pixelMatchesColor(639, 224, (255, 135, 138), tolerance=10) and \
                           pyscreeze.pixelMatchesColor(634, 224, (242, 99, 189), tolerance=10) and \
                           pyscreeze.pixelMatchesColor(644, 224, (255, 243, 143), tolerance=10):
                            self.log("Boss fight detected.")
                            if pyscreeze.pixelMatchesColor(30, 690, (11, 3, 3), tolerance=10):
                                boss_fight_knight(self.log)
                            else:
                                boss_fight_victor(self.log)

                        # Auto Buy Upgrades
                        if self.gui.general_vars["auto_buy_upgrades"].get():
                            self.auto_buy_upgrades()

                        # Auto Ascend
                        if self.gui.general_vars["auto_ascend"].get():
                            self.auto_ascend()


                except (pyscreeze.PyScreezeException, pyautogui.PyAutoGUIException) as e:
                    self.log(f"An error occurred: {e}")
                except Exception as e:
                    self.log(f"An unexpected error occurred: {e}")


            time.sleep(0.1)

    def rage_when_horde(self):
        self.log("Megahorde detected. Raging.")
        pyautogui.press('r')


    def claim_quests(self):
        self.log("Claiming quests.")
        # Open shop window
        pyautogui.click(1163, 655)
        time.sleep(0.15)
        # Click on quest tab
        pyautogui.click(1000, 690)
        time.sleep(0.05)
        # Placeholder for scrolling and claiming
        self.log("Quest claiming logic needs to be fully implemented.")
        # Close Shop
        pyautogui.click(1244, 712)

    def collect_minion(self):
        self.log("Collecting minions.")
        # Click ascension button
        pyautogui.click(95, 90)
        time.sleep(0.4)
        # Click minion tab
        pyautogui.click(332, 680)
        time.sleep(0.2)
        # Placeholder for daily bonus and collection logic
        self.log("Minion collection logic needs to be fully implemented.")
        # Click Exit
        pyautogui.click(570, 694)

    def auto_buy_upgrades(self):
        self.log("Auto-buying upgrades. (Logic not implemented)")

    def auto_ascend(self):
        self.log("Auto-ascending. (Logic not implemented)")

    def log(self, message):
        timestamp = time.strftime("%H:%M:%S")
        self.gui.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.gui.log_text.see(tk.END)

if __name__ == "__main__":
    gui = MainGUI()
    bot = IdleSlayerBot(gui)
    gui.start_stop_btn.config(command=bot.start)
    gui.mainloop()
