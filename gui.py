import tkinter as tk
from tkinter import ttk
import configparser

class MainGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Idle Runner")
        self.geometry("900x200")
        self.configure(bg="#202225")

        self.config = configparser.ConfigParser()
        self.config.read('settings.ini')

        # Main frame
        main_frame = tk.Frame(self, bg="#202225")
        main_frame.pack(fill="both", expand=True)

        # Left navigation panel
        nav_panel = tk.Frame(main_frame, bg="#2F3136", width=160)
        nav_panel.pack(side="left", fill="y")

        # Content panel
        content_panel = tk.Frame(main_frame, bg="#36393F")
        content_panel.pack(side="right", fill="both", expand=True)

        # Notebook (for tabs)
        self.notebook = ttk.Notebook(content_panel)
        self.notebook.pack(expand=True, fill="both")

        # Create tabs
        self.home_tab = ttk.Frame(self.notebook)
        self.general_tab = ttk.Frame(self.notebook)
        self.minigames_tab = ttk.Frame(self.notebook)
        self.crafting_tab = ttk.Frame(self.notebook)
        self.log_tab = ttk.Frame(self.notebook)

        self.notebook.add(self.home_tab, text="Home")
        self.notebook.add(self.general_tab, text="General")
        self.notebook.add(self.minigames_tab, text="Minigames")
        self.notebook.add(self.crafting_tab, text="Crafting")
        self.notebook.add(self.log_tab, text="Log")

        self.create_home_widgets()
        self.create_general_widgets()
        self.create_minigames_widgets()
        self.create_crafting_widgets()
        self.create_log_widgets()
        self.load_settings()


        # Navigation buttons
        buttons = {
            "Home": lambda: self.notebook.select(self.home_tab),
            "General": lambda: self.notebook.select(self.general_tab),
            "Minigames": lambda: self.notebook.select(self.minigames_tab),
            "Crafting": lambda: self.notebook.select(self.crafting_tab),
            "Log": lambda: self.notebook.select(self.log_tab),
        }

        for i, (text, command) in enumerate(buttons.items()):
            btn = tk.Button(nav_panel, text=text, command=command, bg="#40444B", fg="white", relief="flat")
            btn.pack(fill="x", pady=2, padx=5)

        # Start/Stop and Exit buttons
        action_panel = tk.Frame(nav_panel, bg="#2F3136")
        action_panel.pack(side="bottom", fill="x", pady=10)

        self.start_stop_btn = tk.Button(action_panel, text="Start/Stop", bg="#40444B", fg="white", relief="flat")
        self.start_stop_btn.pack(side="left", fill="x", expand=True, padx=5)
        exit_btn = tk.Button(action_panel, text="Exit", command=self.on_exit, bg="#40444B", fg="white", relief="flat")
        exit_btn.pack(side="right", fill="x", expand=True, padx=5)


    def create_home_widgets(self):
        label = tk.Label(self.home_tab, text="Welcome to Idle Runner", font=("Helvetica", 16))
        label.pack(pady=20)

        # Add buttons from the original script
        github_btn = tk.Button(self.home_tab, text="GitHub")
        github_btn.pack(pady=5)

        instructions_btn = tk.Button(self.home_tab, text="Instructions")
        instructions_btn.pack(pady=5)

        update_btn = tk.Button(self.home_tab, text="Check for Updates")
        update_btn.pack(pady=5)

    def create_general_widgets(self):
        self.general_vars = {
            "circle_portals": tk.BooleanVar(),
            "disable_rage": tk.BooleanVar(),
            "auto_buy_upgrades": tk.BooleanVar(),
            "auto_ascend": tk.BooleanVar(),
            "jump_rate": tk.IntVar(value=150),
            "auto_buy_timer": tk.IntVar(value=10),
            "auto_ascend_timer": tk.IntVar(value=10)
        }

        # Checkboxes
        tk.Checkbutton(self.general_tab, text="Circle Portals", variable=self.general_vars["circle_portals"]).grid(row=0, column=0, sticky="w", padx=10, pady=5)
        tk.Checkbutton(self.general_tab, text="Disable Rage on Horde", variable=self.general_vars["disable_rage"]).grid(row=1, column=0, sticky="w", padx=10, pady=5)
        tk.Checkbutton(self.general_tab, text="Auto Buy Upgrades", variable=self.general_vars["auto_buy_upgrades"]).grid(row=2, column=0, sticky="w", padx=10, pady=5)
        tk.Checkbutton(self.general_tab, text="Auto Ascend", variable=self.general_vars["auto_ascend"]).grid(row=3, column=0, sticky="w", padx=10, pady=5)

        # Timer inputs
        tk.Entry(self.general_tab, textvariable=self.general_vars["auto_buy_timer"], width=5).grid(row=2, column=1, padx=5)
        tk.Entry(self.general_tab, textvariable=self.general_vars["auto_ascend_timer"], width=5).grid(row=3, column=1, padx=5)

        # Jump Rate Slider
        tk.Label(self.general_tab, text="Jump Rate:").grid(row=4, column=0, sticky="w", padx=10, pady=5)
        tk.Scale(self.general_tab, from_=0, to=300, orient="horizontal", variable=self.general_vars["jump_rate"]).grid(row=4, column=1, columnspan=2, sticky="ew")

    def create_minigames_widgets(self):
        self.minigames_vars = {
            "skip_bonus_stage": tk.BooleanVar(),
            "no_lockpicking": tk.BooleanVar(),
            "no_reinforced_crystal_saver": tk.BooleanVar(),
            "perfect_chest_hunt": tk.BooleanVar()
        }
        tk.Checkbutton(self.minigames_tab, text="Skip Bonus Stage", variable=self.minigames_vars["skip_bonus_stage"]).pack(anchor="w", padx=10, pady=5)
        tk.Checkbutton(self.minigames_tab, text="No Lockpicking", variable=self.minigames_vars["no_lockpicking"]).pack(anchor="w", padx=10, pady=5)
        tk.Checkbutton(self.minigames_tab, text="No Reinforced Crystal Saver", variable=self.minigames_vars["no_reinforced_crystal_saver"]).pack(anchor="w", padx=10, pady=5)
        tk.Checkbutton(self.minigames_tab, text="Perfect Chest Hunt", variable=self.minigames_vars["perfect_chest_hunt"]).pack(anchor="w", padx=10, pady=5)

    def create_crafting_widgets(self):
        self.crafting_vars = {
            "craft_soul_bonus": tk.BooleanVar(),
            "craft_bidimensional_staff": tk.BooleanVar(),
            "craft_dimensional_staff": tk.BooleanVar(),
            "craft_rage_pill": tk.BooleanVar()
        }
        tk.Checkbutton(self.crafting_tab, text="Craft Soul Bonus", variable=self.crafting_vars["craft_soul_bonus"]).pack(anchor="w", padx=10, pady=5)
        tk.Checkbutton(self.crafting_tab, text="Craft Bidimensional Staff", variable=self.crafting_vars["craft_bidimensional_staff"]).pack(anchor="w", padx=10, pady=5)
        tk.Checkbutton(self.crafting_tab, text="Craft Dimensional Staff", variable=self.crafting_vars["craft_dimensional_staff"]).pack(anchor="w", padx=10, pady=5)
        tk.Checkbutton(self.crafting_tab, text="Craft Rage Pill", variable=self.crafting_vars["craft_rage_pill"]).pack(anchor="w", padx=10, pady=5)

    def create_log_widgets(self):
        self.log_text = tk.Text(self.log_tab, height=10, width=50, bg="black", fg="#4CFF00")
        self.log_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        self.data_log_text = tk.Text(self.log_tab, height=10, width=50, bg="black", fg="#FFBB00")
        self.data_log_text.pack(side="right", fill="both", expand=True, padx=5, pady=5)

    def save_settings(self):
        if not self.config.has_section('Settings'):
            self.config.add_section('Settings')

        all_vars = {**self.general_vars, **self.minigames_vars, **self.crafting_vars}
        for name, var in all_vars.items():
            self.config.set('Settings', name, str(var.get()))

        with open('settings.ini', 'w') as configfile:
            self.config.write(configfile)

    def load_settings(self):
        if not self.config.has_section('Settings'):
            return

        settings = self.config['Settings']
        all_vars = {**self.general_vars, **self.minigames_vars, **self.crafting_vars}

        for name, var in all_vars.items():
            value = settings.get(name)
            if value is not None:
                if isinstance(var, tk.BooleanVar):
                    var.set(value.lower() in ('true', '1', 't'))
                else:
                    var.set(value)

    def on_exit(self):
        self.save_settings()
        self.quit()


if __name__ == "__main__":
    app = MainGUI()
    app.mainloop()
