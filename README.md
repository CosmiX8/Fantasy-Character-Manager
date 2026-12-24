# Fantasy Character Manager

**Python • Tkinter • Object-oriented programming • CSV storage**

The Fantasy Character Manager is a desktop application for creating, organising and managing fantasy characters. It combines an optional command-line interface with a redesigned graphical interface featuring a dark-fantasy theme, an interactive character roster and individual hero profiles.

The project uses Python classes to represent different character types and a manager class to handle the character collection, searching, wealth calculations and CSV storage.

## Features

- **Recruit characters** — create a character with a name, race, role, skill level and wealth.
- **Choose character details** — select from the supported races and roles, and enter equipment or magical abilities.
- **Support different character types** — Warriors have weapons and armour; Mages have spells and mana.
- **View the roster** — display characters in a table showing their main details and role-related attributes.
- **Inspect a character** — select a character to view a profile with skill, mana and wealth meters, plus equipment and ability slots.
- **Delete characters** — remove a selected character from the collection after confirmation.
- **Search by name** — find characters using a full name or part of a name, without case sensitivity.
- **Calculate total wealth** — add together the gold held by all characters.
- **Save and load** — store character records in CSV files and restore them in a later session.
- **Use two interfaces** — start the graphical application by default or choose the optional text-based menu.

## Getting started

### Requirements

- Python 3
- Tkinter, which is included with many standard Python installations
- A desktop environment capable of displaying graphical windows to use the GUI

### Download and run

1. Download and extract the repository.
2. Open a terminal in the project folder.
3. Run the application using the command for your operating system.

**macOS or Linux**

```bash
python3 main.py
```

**Windows**

```bash
py main.py
```

The graphical interface opens by default.

### Use the command-line interface

To start the text-based menu instead, run:

**macOS or Linux**

```bash
python3 main.py --cli
```

**Windows**

```bash
py main.py --cli
```

The command-line interface provides the same main character-management operations. It also includes an option to open the graphical interface.

## Using the application

### Graphical interface

The main window is organised into three areas:

- **Toolbar** — use Recruit to add a character, Inspect to view the selected character, Banish to delete it, Search to find characters, or Show All to restore the full roster.
- **The Fellowship** — the central table lists each character's name, race, role, skill, wealth and equipment or magical details.
- **Hero dossier** — selecting a row updates the profile panel with the character's details and visual meters. The lower section displays equipment and known abilities.

The file controls allow you to load a CSV file, save the current collection or view the combined wealth of all characters.

### Character input rules

| **Field** | **Accepted input** |
| --- | --- |
| Name | A non-empty name using letters, spaces, apostrophes or hyphens |
| Race | Elf, Dwarf or Human |
| Role | Warrior or Mage |
| Skill | Whole number from 1 to 5 |
| Wealth | Whole number of 0 or more gold coins |
| Weapon | Sword or Axe |
| Armour | Chainmail or Plate |
| Spell | Fireball or Lightning |
| Mana | Whole number from 0 to 100 |

The graphical form checks the weapon, armour, spell and mana fields as well as the shared character details. The character model classes also validate their own role-specific attributes. The optional command-line interface asks for Warrior equipment or Mage details according to the selected role.

Recognised race, role, equipment and spell values are normalised to title case.

### Command-line menu

| **Option** | **What it does** |
| --- | --- |
| 1 | Add a character using text prompts |
| 2 | List all characters |
| 3 | Search by a full or partial name |
| 4 | Calculate total wealth |
| 5 | Save characters to a CSV file |
| 6 | Load characters from a CSV file |
| 7 | Open the graphical interface |
| 0 | Exit |

## How it works

- **Character class** — provides the shared attributes: name, race, role, skill and wealth. Setter methods validate values before storing them.
- **Warrior and Mage classes** — inherit from `Character` and add their own attributes. A Warrior has a weapon and armour; a Mage has a spell and mana points. Their `display()` and `get_details()` methods provide character-specific information.
- **FlexibleCharacter class** — supports the graphical form and CSV restoration by storing the shared fields and all four optional equipment or magic fields. This allows the GUI to use one character model for either role.
- **CharacterManager class** — maintains the collection of characters. It can add and remove characters, return the roster, search names and calculate total wealth.
- **Graphical interface** — `gui.py` builds the Tkinter window, table, profile panel, dialogs and file controls. Selecting a character refreshes the dossier to show that character's details.
- **Command-line interface** — `main.py` provides a text menu when the program is started with `--cli`. It uses the same manager and character classes as the GUI.
- **CSV storage** — the manager writes the nine character fields to a CSV file. During loading, each record is rebuilt and validated before the existing collection is replaced.

## Saving and loading

The application uses these CSV columns:

```text
name, race, role, skill, wealth, weapon, armour, spell, mana_points
```

In the graphical interface, use **Save Chronicle (CSV)** and choose a filename and location. Use **Load Chronicle (CSV)** to select a saved file. In the command-line interface, enter a filename when prompted; pressing Enter uses `sample_characters.csv`.

Saving uses a temporary file before replacing the destination file. This helps protect the previous save if writing the new file fails. Loading builds and validates a temporary collection first. The current character collection is only replaced after all non-empty rows have loaded successfully.

Keep backup copies of important CSV files. Loading a valid file replaces the characters currently in the application; it does not merge the two collections.

## Project structure

| **File** | **Purpose** |
| --- | --- |
| `main.py` | Application entry point and optional command-line menu |
| `gui.py` | Tkinter graphical interface and user interactions |
| `models.py` | Character, Warrior, Mage and FlexibleCharacter classes, plus CSV record conversion |
| `manager.py` | Character collection, searching, wealth totals and CSV persistence |
| `README.md` | Project documentation |

## Development and testing

The project separates character data, collection management and the user interface into different modules. This makes the code easier to maintain and allows the GUI and command-line interface to use the same underlying classes.

Useful areas to test include:

- **Character validation** — try an empty or incorrectly formatted name, an unsupported race or role, and skill values outside the range of 1 to 5.
- **Numeric fields** — check that wealth cannot be negative and that mana must be a whole number from 0 to 100.
- **Character-specific details** — test valid and invalid weapons, armour and spells.
- **Searching** — search using different capitalisation, partial names, blank input and names that do not exist.
- **Roster actions** — add characters, inspect the selected character, delete a character and use Show All after a search.
- **Wealth calculation** — check the total with several characters and with an empty collection.
- **CSV saving** — check that the file contains the header and all character fields, including blank optional fields.
- **CSV loading** — test a valid file, an empty file, missing columns and invalid character records. Confirm that invalid data does not replace the current collection.
- **Both interfaces** — check that the GUI and command-line interface can perform the expected management and file operations.

## What I learned

- **Object-oriented programming** — inheritance allows Warriors and Mages to share common character attributes while keeping their own specialised details.
- **Encapsulation and validation** — setter methods help keep character data within the accepted rules.
- **Separation of concerns** — placing models, management logic and GUI code in separate files makes the project easier to understand and develop.
- **GUI development** — Tkinter can be used to build a more complete desktop experience with tables, dialogs, buttons and profile panels.
- **File handling** — CSV files provide a straightforward way to preserve character data between sessions.
- **Error handling** — validating user input and handling file errors helps the application respond more clearly when something goes wrong.

## Improvements I want to make

- **Role-specific form fields** — show only the equipment fields for Warriors or the magic fields for Mages, rather than displaying every optional field at once.
- **More flexible character editing** — allow an existing character to be updated without deleting and recreating it.
- **Unique character IDs** — give each character an identifier so that characters with the same name can be distinguished more easily.
- **More automated tests** — add unit tests for model validation, searching, wealth calculations and CSV error handling.
- **Improved CSV compatibility** — provide a clear conversion process if the CSV format changes in a future version.
- **Clearer feedback** — improve status messages and empty-state guidance for users who are new to the application.

These changes would help make the application easier to use, maintain and extend while building on the object-oriented design and file-handling skills developed in the project.

## Copyright & License
Copyright (c) 2026 [CosmiX8]. All Rights Reserved.

This repository is made public exclusively for viewing, educational and evaluation purposes as part of a personal software development portfolio.

No permission is granted to copy, modify, distribute, sublicense, reproduce, or use the source code or any part of this project for commercial or non-commercial purposes without explicit written permission from the copyright holder.

The project, including its Python source code, graphical user interface and associated materials, remains the intellectual property of the copyright holder.

This project is provided for demonstration and educational purposes only.
