import argparse
import sys

from manager import CharacterManager
from models import Warrior, Mage
from gui import run_app


def run_cli():
#Optional text-based interface using the same classes and manager.
    manager = CharacterManager()

    while True:
        print("\nFANTASY CHARACTER MANAGER")
        print("1. Add a character")
        print("2. List all characters")
        print("3. Search by name")
        print("4. Calculate total wealth")
        print("5. Save characters to CSV")
        print("6. Load characters from CSV")
        print("7. Open graphical interface")
        print("0. Exit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                name = input("Name: ").strip()
                race = input("Race (Elf/Dwarf/Human): ").strip()
                role = input("Role (Warrior/Mage): ").strip().title()
                skill = int(input("Skill (1-5): ").strip())
                wealth = int(input("Wealth in gold: ").strip())

                if role == "Warrior":
                    weapon = input("Weapon (Sword/Axe): ").strip()
                    armour = input("Armour (Chainmail/Plate): ").strip()
                    character = Warrior(name, race, skill, wealth, weapon, armour)
                elif role == "Mage":
                    spell = input("Spell (Fireball/Lightning): ").strip()
                    mana = int(input("Mana points (0-100): ").strip())
                    character = Mage(name, race, skill, wealth, spell, mana)
                else:
                    raise ValueError("Role must be Warrior or Mage.")

                manager.add_character(character)
                print("Character added successfully.")

            elif choice == "2":
                characters = manager.list_characters()
                if not characters:
                    print("No characters have been added.")
                for number, character in enumerate(characters, start=1):
                    print(f"{number}. {character.display()}")

            elif choice == "3":
                query = input("Enter a name or part of a name: ")
                matches = manager.search_characters(query)
                if matches:
                    for character in matches:
                        print(character.display())
                else:
                    print("No matching characters found.")

            elif choice == "4":
                print(f"Total wealth: {manager.total_wealth():,} gold coins")

            elif choice == "5":
                filename = input("CSV filename [sample_characters.csv]: ").strip()
                filename = filename or "sample_characters.csv"
                print(f"Saved {manager.save_to_csv(filename)} character(s).")

            elif choice == "6":
                filename = input("CSV filename [sample_characters.csv]: ").strip()
                filename = filename or "sample_characters.csv"
                print(f"Loaded {manager.load_from_csv(filename)} character(s).")

            elif choice == "7":
                run_app()

            elif choice == "0":
                print("Thank you for using the Fantasy Character Manager.")
                break

            else:
                print("Invalid choice. Enter a number from 0 to 7.")

        except (ValueError, TypeError) as error:
            print(f"Input error: {error}")
        except FileNotFoundError:
            print("The CSV file could not be found.")
        except OSError as error:
            print(f"File error: {error}")


def main():
    parser = argparse.ArgumentParser(description="Fantasy Character Manager")
    parser.add_argument(
        "--cli", action="store_true",
        help="start the optional command-line interface instead of the GUI"
    )
    args = parser.parse_args()

    if args.cli:
        run_cli()
    else:
        try:
            run_app()
        except tk.TclError as error:
            print(f"Could not start the graphical interface: {error}", file=sys.stderr)
            print("Try running with --cli if a graphical display is unavailable.", file=sys.stderr)
            raise SystemExit(1)


if __name__ == "__main__":
    # tkinter is imported here for the startup error handler.
    import tkinter as tk
    main()
