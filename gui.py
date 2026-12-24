import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog

from manager import CharacterManager
from models import (
    Character, Warrior, Mage, VALID_RACES, VALID_ROLES,
    VALID_WEAPONS, VALID_ARMOURS, VALID_SPELLS
)


class FlexibleCharacter(Character):
    """Character allowing independent Warrior and Mage selections."""
    def __init__(self, name, race, role, skill, wealth,
                 weapon, armour, spell, mana):
        super().__init__(name, race, role, skill, wealth)
        self.weapon, self.armour = weapon, armour
        self.spell, self.mana = spell, mana

    def get_details(self):
        details = super().get_details()
        details.update({
            "weapon": self.weapon, "armour": self.armour,
            "spell": self.spell, "mana_points": self.mana
        })
        return details

    def display(self):
        return (f"{super().display()} | Weapon: {self.weapon} | "
                f"Armour: {self.armour} | Spell: {self.spell} | Mana: {self.mana}")


class CharacterManagerGUI:
    BG = "#121216"
    PANEL = "#1d1c20"
    PANEL2 = "#252329"
    GOLD = "#c8aa6e"
    GOLD_BRIGHT = "#f0d79b"
    TEXT = "#e9e0cf"
    MUTED = "#a79b87"
    RED = "#a83f49"
    BLUE = "#477db5"
    GREEN = "#4c936b"
    LINE = "#5c4b32"

    def __init__(self, root):
        self.root = root
        self.manager = CharacterManager()
        self.root.title("Fantasy Character Manager")
        self.root.geometry("1180x760")
        self.root.minsize(850, 570)
        self.root.configure(bg=self.BG)
        self._configure_styles()
        self.build_interface()
        self.refresh_table()

    def _configure_styles(self):
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Treeview", background="#19191e", foreground=self.TEXT,
                        fieldbackground="#19191e", rowheight=34,
                        borderwidth=0, font=("TkFixedFont", 10))
        style.configure("Treeview.Heading", background="#302b25",
                        foreground=self.GOLD_BRIGHT, relief="flat",
                        font=("Georgia", 10, "bold"), padding=(8, 10))
        style.map("Treeview", background=[("selected", "#59452b")],
                  foreground=[("selected", "#fff4d8")])
        style.configure("Vertical.TScrollbar", background="#302b25",
                        troughcolor=self.BG, arrowcolor=self.GOLD)
        style.configure("TCombobox", fieldbackground="#111116",
                        background="#302b25", foreground=self.TEXT,
                        arrowcolor=self.GOLD, padding=6)
        style.map("TCombobox", fieldbackground=[("readonly", "#111116")],
                  foreground=[("readonly", self.TEXT)])

    def _label(self, parent, text, size=10, color=None, font="TkDefaultFont",
               bold=False, **kwargs):
        return tk.Label(parent, text=text, bg=kwargs.pop("bg", parent.cget("bg")),
                        fg=color or self.TEXT, font=(font, size, "bold" if bold else "normal"),
                        **kwargs)

    def _panel(self, parent, title, **pack):
        shell = tk.Frame(parent, bg=self.LINE, padx=1, pady=1)
        shell.pack(**pack)
        inner = tk.Frame(shell, bg=self.PANEL, padx=14, pady=12)
        inner.pack(fill="both", expand=True)
        tk.Label(inner, text=title.upper(), bg=self.PANEL, fg=self.GOLD_BRIGHT,
                 font=("Georgia", 11, "bold")).pack(anchor="w", pady=(0, 9))
        tk.Frame(inner, bg=self.LINE, height=1).pack(fill="x", pady=(0, 10))
        return inner

    def _button(self, parent, text, command, primary=False):
        # High-contrast RPG buttons: clearly separated from the dark panels.
        normal = "#72552f" if primary else "#292522"
        active = "#a17b42" if primary else "#494039"
        foreground = "#000000"
        border = "#756441"
        b = tk.Button(
            parent, text=text, command=command,
            bg=normal, fg=foreground,
            activebackground=active, activeforeground="#111111",
            disabledforeground="#8b8170",
            relief="raised", bd=2, highlightthickness=1,
            highlightbackground=border, highlightcolor="#fff0bd",
            padx=16, pady=10,
            font=("Georgia", 10, "bold"),
            cursor="hand2",
            takefocus=True
        )
        b.bind("<Enter>", lambda _e: b.configure(
            bg=active, highlightbackground="#fff0bd"))
        b.bind("<Leave>", lambda _e: b.configure(
            bg=normal, highlightbackground=border))
        b.bind("<FocusIn>", lambda _e: b.configure(
            highlightbackground="#ffffff", highlightthickness=2))
        b.bind("<FocusOut>", lambda _e: b.configure(
            highlightbackground=border, highlightthickness=1))
        return b

    def build_interface(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=18, pady=14)
        outer.pack(fill="both", expand=True)

        # In-game HUD masthead
        header = tk.Frame(outer, bg="#201d1b", highlightbackground=self.GOLD,
                          highlightthickness=1, padx=16, pady=12)
        header.pack(fill="x")
        emblem = tk.Label(header, text="✦", bg="#201d1b", fg=self.GOLD_BRIGHT,
                          font=("Georgia", 28))
        emblem.pack(side="left", padx=(2, 13))
        titlebox = tk.Frame(header, bg="#201d1b")
        titlebox.pack(side="left", fill="x", expand=True)
        tk.Label(titlebox, text="FANTASY CHARACTER MANAGER", bg="#201d1b",
                 fg=self.GOLD_BRIGHT, font=("Georgia", 19, "bold")).pack(anchor="w")
        tk.Label(titlebox, text="A chronicle of heroes, relics and fortunes",
                 bg="#201d1b", fg=self.MUTED, font=("TkDefaultFont", 9)).pack(anchor="w", pady=(2, 0))
        self.hud_count = tk.Label(header, text="0 SOULS", bg="#201d1b",
                                  fg=self.GOLD, font=("TkFixedFont", 10, "bold"))
        self.hud_count.pack(side="right", padx=8)

        toolbar = tk.Frame(outer, bg=self.BG)
        toolbar.pack(fill="x", pady=(13, 8))
        actions = [
            ("✚  Recruit", self.add_character, True),
            ("◈  Inspect", self.view_details, False),
            ("⌫  Banish", self.delete_character, False),
            ("⌕  Search", self.search_characters, False),
            ("↻  Show All", self.refresh_table, False),
        ]
        for text, cmd, primary in actions:
            self._button(toolbar, text, cmd, primary).pack(side="left", padx=(0, 7))

        filebar = tk.Frame(outer, bg=self.BG)
        filebar.pack(fill="x", pady=(0, 12))
        for text, cmd in [("Load Chronicle (CSV)", self.load_csv),
                          ("Save Chronicle (CSV)", self.save_csv),
                          ("Treasury", self.show_total_wealth)]:
            self._button(filebar, text, cmd).pack(side="left", padx=(0, 7))

        content = tk.Frame(outer, bg=self.BG)
        content.pack(fill="both", expand=True)

        roster = self._panel(content, "✧  The Fellowship", side="left",
                             padx=(0, 10), pady=0, fill="both", expand=True)
        roster.pack_propagate(False)
        tablewrap = tk.Frame(roster, bg=self.PANEL)
        tablewrap.pack(fill="both", expand=True)
        columns = ("name", "race", "role", "skill", "wealth", "special")
        self.table = ttk.Treeview(tablewrap, columns=columns, show="headings",
                                  selectmode="browse")
        headings = {"name": "HERO", "race": "KIN", "role": "CALLING",
                    "skill": "RANK", "wealth": "GOLD", "special": "RELICS & ARCANA"}
        widths = {"name": 155, "race": 75, "role": 85, "skill": 60,
                  "wealth": 95, "special": 270}
        for col in columns:
            self.table.heading(col, text=headings[col])
            self.table.column(col, width=widths[col], minwidth=55,
                              anchor="w", stretch=(col in ("name", "special")))
        scroll = ttk.Scrollbar(tablewrap, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scroll.set)
        self.table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.table.bind("<<TreeviewSelect>>", self._selection_changed)
        self.table.bind("<Double-1>", lambda _e: self.view_details())

        side = tk.Frame(content, bg=self.BG, width=245)
        side.pack(side="right", fill="y")
        side.pack_propagate(False)
        profile = self._panel(side, "✧  Hero dossier", fill="x", pady=(0, 10))
        self.portrait = tk.Label(profile, text="♜", bg="#302b25", fg=self.GOLD,
                                 font=("Georgia", 34), width=5, height=2,
                                 relief="ridge", bd=2)
        self.portrait.pack(pady=(2, 8))
        self.profile_name = tk.Label(profile, text="NO HERO SELECTED", bg=self.PANEL,
                                     fg=self.GOLD_BRIGHT, font=("Georgia", 11, "bold"),
                                     wraplength=190)
        self.profile_name.pack()
        self.profile_sub = tk.Label(profile, text="Choose an adventurer from the roster",
                                    bg=self.PANEL, fg=self.MUTED,
                                    font=("TkDefaultFont", 9), wraplength=190)
        self.profile_sub.pack(pady=(5, 12))
        self.meters = {}
        self._meter(profile, "SKILL RANK", "skill", self.GOLD)
        self._meter(profile, "MANA", "mana", self.BLUE)
        self._meter(profile, "TREASURY", "wealth", self.GREEN)
        inventory = self._panel(side, "✧  Equipped & known", fill="both", expand=True)
        self.slots = {}
        for key, symbol, label in [
            ("weapon", "⚔", "WEAPON"), ("armour", "⬟", "ARMOUR"),
            ("spell", "✧", "SPELL"), ("mana_points", "◉", "MANA")
        ]:
            slot = tk.Frame(inventory, bg="#111116", highlightbackground="#54452f",
                            highlightthickness=1, padx=8, pady=7)
            slot.pack(fill="x", pady=3)
            tk.Label(slot, text=symbol, bg="#111116", fg=self.GOLD,
                     font=("Georgia", 15)).pack(side="left", padx=(0, 8))
            textbox = tk.Frame(slot, bg="#111116")
            textbox.pack(side="left", fill="x", expand=True)
            tk.Label(textbox, text=label, bg="#111116", fg=self.MUTED,
                     font=("TkFixedFont", 8)).pack(anchor="w")
            value = tk.Label(textbox, text="—", bg="#111116", fg=self.TEXT,
                             font=("TkDefaultFont", 10, "bold"), wraplength=140)
            value.pack(anchor="w")
            self.slots[key] = value

        self.status = tk.StringVar(value="The archive awaits your command.")
        statusbar = tk.Frame(outer, bg="#211e1b", highlightbackground=self.LINE,
                             highlightthickness=1, padx=10, pady=7)
        statusbar.pack(fill="x", pady=(12, 0))
        tk.Label(statusbar, text="✦", bg="#211e1b", fg=self.GOLD).pack(side="left", padx=(0, 8))
        tk.Label(statusbar, textvariable=self.status, bg="#211e1b",
                 fg=self.MUTED, anchor="w", font=("TkFixedFont", 9)).pack(side="left", fill="x")

    def _meter(self, parent, label, key, color):
        row = tk.Frame(parent, bg=self.PANEL)
        row.pack(fill="x", pady=4)
        tk.Label(row, text=label, bg=self.PANEL, fg=self.MUTED,
                 font=("TkFixedFont", 8)).pack(anchor="w")
        bar = tk.Canvas(row, height=9, bg="#101014", highlightthickness=0)
        bar.pack(fill="x", pady=(3, 0))
        self.meters[key] = (bar, color)

    def _draw_meter(self, key, fraction):
        bar, color = self.meters[key]
        bar.delete("all")
        width = max(1, bar.winfo_width())
        bar.create_rectangle(0, 0, width, 9, fill="#101014", outline="")
        bar.create_rectangle(0, 0, width * max(0, min(1, fraction)), 9,
                             fill=color, outline="")

    def _selection_changed(self, _event=None):
        character = self.selected_character(silent=True)
        if character is None:
            return
        d = character.get_details()
        self.profile_name.configure(text=d["name"].upper())
        self.profile_sub.configure(text=f'{d["race"]}  •  {d["role"]}')
        self._draw_meter("skill", d["skill"] / 5)
        self._draw_meter("mana", (d["mana_points"] if isinstance(d["mana_points"], int) else 0) / 100)
        self._draw_meter("wealth", min(d["wealth"] / 1000, 1))
        for key, label in self.slots.items():
            value = d[key]
            label.configure(text=(f"{value:,}" if key == "wealth" and isinstance(value, int)
                                  else str(value) if value != "" else "None"))
        self.portrait.configure(text="♞" if d["role"] == "Warrior" else "✧")

    def refresh_table(self, characters=None):
        for item in self.table.get_children():
            self.table.delete(item)
        records = self.manager.list_characters() if characters is None else characters
        for character in records:
            d = character.get_details()
            special = "  •  ".join(x for x in (
                d["weapon"], d["armour"], d["spell"],
                f'{d["mana_points"]} mana' if d["mana_points"] != "" else ""
            ) if x) or "—"
            self.table.insert("", "end", iid=str(id(character)),
                              values=(d["name"], d["race"], d["role"],
                                      d["skill"], f'{d["wealth"]:,}', special))
        self.hud_count.configure(text=f"{len(self.manager.list_characters())} SOULS")
        self.status.set(f"{len(records)} hero(s) displayed.")
        for key in self.slots:
            self.slots[key].configure(text="—")
        self.profile_name.configure(text="NO HERO SELECTED")
        self.profile_sub.configure(text="Choose an hero from the roster")
        for key in self.meters:
            self._draw_meter(key, 0)

    def selected_character(self, silent=False):
        selected = self.table.selection()
        if not selected:
            if not silent:
                messagebox.showwarning("No selection", "Choose an hero from the roster first.", parent=self.root)
            return None
        for character in self.manager.list_characters():
            if str(id(character)) == selected[0]:
                return character
        return None

    def _dialog(self, title, geometry):
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.geometry(geometry)
        dialog.configure(bg=self.BG)
        dialog.transient(self.root)
        dialog.grab_set()
        dialog.resizable(False, False)
        return dialog

    def add_character(self):
        dialog = self._dialog("Recruit an Character", "510x650")
        shell = tk.Frame(dialog, bg=self.LINE, padx=1, pady=1)
        shell.pack(fill="both", expand=True, padx=14, pady=14)
        frame = tk.Frame(shell, bg=self.PANEL, padx=20, pady=16)
        frame.pack(fill="both", expand=True)
        tk.Label(frame, text="NEW CHARACTER", bg=self.PANEL, fg=self.GOLD_BRIGHT,
                 font=("Georgia", 16, "bold")).grid(row=0, column=0, columnspan=2, pady=(0, 15))
        frame.columnconfigure(1, weight=1)
        fields = {}
        def label(text, row):
            tk.Label(frame, text=text.upper(), bg=self.PANEL, fg=self.MUTED,
                     font=("TkFixedFont", 9)).grid(row=row, column=0, sticky="w", padx=(0, 12), pady=7)
        def entry(text, row):
            label(text, row)
            w = tk.Entry(frame, bg="#111116", fg=self.TEXT, insertbackground=self.GOLD,
                         relief="flat", highlightthickness=1, highlightbackground="#51432f",
                         font=("TkDefaultFont", 10))
            w.grid(row=row, column=1, sticky="ew", pady=6, ipady=6)
            fields[text] = w
            return w
        def dropdown(text, row, values):
            label(text, row)
            v = tk.StringVar()
            w = ttk.Combobox(frame, textvariable=v, values=values, state="readonly")
            w.grid(row=row, column=1, sticky="ew", pady=6)
            fields[text] = v
            return v
        name_entry = entry("Character Name", 1)
        race_var = dropdown("Race", 2, VALID_RACES)
        role_var = dropdown("Role", 3, VALID_ROLES)
        skill_entry = entry("Skill Level (1-5)", 4)
        wealth_entry = entry("Wealth (Gold coins)", 5)
        weapon_var = dropdown("Weapon", 6, VALID_WEAPONS)
        armour_var = dropdown("Armour", 7, VALID_ARMOURS)
        spell_var = dropdown("Spell", 8, VALID_SPELLS)
        mana_entry = entry("Mana Points (0-100)", 9)

        def submit():
            try:
                name, race, role = name_entry.get().strip(), race_var.get(), role_var.get()
                if not name: raise ValueError("Please enter a character name.")
                if not race: raise ValueError("Please select a race.")
                if not role: raise ValueError("Please select a role.")
                skill_text, wealth_text = skill_entry.get().strip(), wealth_entry.get().strip()
                if not skill_text.isdigit(): raise ValueError("Skill must be a whole number.")
                if not wealth_text.isdigit(): raise ValueError("Wealth must be a whole number.")
                skill, wealth = int(skill_text), int(wealth_text)
                if not 1 <= skill <= 5: raise ValueError("Skill must be between 1 and 5.")
                weapon, armour, spell = weapon_var.get(), armour_var.get(), spell_var.get()
                if weapon not in VALID_WEAPONS: raise ValueError("Please select a valid weapon.")
                if armour not in VALID_ARMOURS: raise ValueError("Please select valid armour.")
                if spell not in VALID_SPELLS: raise ValueError("Please select a valid spell.")
                mana_text = mana_entry.get().strip()
                if not mana_text.isdigit(): raise ValueError("Mana must be a whole number.")
                mana = int(mana_text)
                if not 0 <= mana <= 100: raise ValueError("Mana must be between 0 and 100.")
                character = FlexibleCharacter(name, race, role, skill, wealth, weapon, armour, spell, mana)
                self.manager.add_character(character)
                self.refresh_table()
                messagebox.showinfo("Recruitment complete", f"{name} joined the fellowship.", parent=dialog)
                dialog.destroy()
            except (ValueError, TypeError) as error:
                messagebox.showerror("Invalid offering", str(error), parent=dialog)
        buttons = tk.Frame(frame, bg=self.PANEL)
        buttons.grid(row=10, column=0, columnspan=2, pady=(16, 0))
        self._button(buttons, "Recruit", submit, True).pack(side="left", padx=5)
        self._button(buttons, "Cancel", dialog.destroy).pack(side="left", padx=5)
        name_entry.focus_set()

    def view_details(self):
        character = self.selected_character()
        if character is not None:
            messagebox.showinfo("Hero dossier", character.display(), parent=self.root)

    def delete_character(self):
        character = self.selected_character()
        if character is not None and messagebox.askyesno(
                "Confirm banishment", f"Banish {character.get_name()} from the fellowship?",
                parent=self.root):
            self.manager.remove_character(character)
            self.refresh_table()

    def search_characters(self):
        query = simpledialog.askstring("Seek an Hero", "Enter a character name:", parent=self.root)
        if query is None:
            return
        try:
            matches = self.manager.search_characters(query)
            self.refresh_table(matches)
            if not matches:
                messagebox.showinfo("Search", "No matching adventurers found.", parent=self.root)
        except ValueError as error:
            messagebox.showwarning("Search", str(error), parent=self.root)

    def show_total_wealth(self):
        total = self.manager.total_wealth()
        messagebox.showinfo("Royal treasury", f"Total wealth: {total:,} gold coins.", parent=self.root)

    def save_csv(self):
        filename = filedialog.asksaveasfilename(
            parent=self.root, defaultextension=".csv",
            initialfile="sample_characters.csv", filetypes=[("CSV files", "*.csv")])
        if not filename:
            return
        try:
            count = self.manager.save_to_csv(filename)
            messagebox.showinfo("Chronicle saved", f"{count} characters saved.", parent=self.root)
        except OSError as error:
            messagebox.showerror("Save error", str(error), parent=self.root)

    def load_csv(self):
        filename = filedialog.askopenfilename(parent=self.root, filetypes=[("CSV files", "*.csv")])
        if not filename:
            return
        try:
            count = self.manager.load_from_csv(filename)
            self.refresh_table()
            messagebox.showinfo("Chronicle restored", f"{count} characters loaded.", parent=self.root)
        except (OSError, ValueError) as error:
            messagebox.showerror("Load error", str(error), parent=self.root)


def run_app():
    root = tk.Tk()
    CharacterManagerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()
