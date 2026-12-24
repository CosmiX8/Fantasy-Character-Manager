#Collection management and CSV persistence for the Fantasy Character Manager

import csv
import os
from pathlib import Path

from models import character_from_record, Character

CSV_FIELDS = [
    "name",
    "race",
    "role",
    "skill",
    "wealth",
    "weapon",
    "armour",
    "spell",
    "mana_points",
]


class CharacterManager:
    """Stores character objects and provides search, totals, save and load."""

    def __init__(self):
        self._characters = []

    @property
    def characters(self):
        """Return a copy of the character collection."""
        return list(self._characters)

    def add_character(self, character):
        """Add any valid Character object."""
        if not isinstance(character, Character):
            raise TypeError(
                "Only Character, Warrior, Mage or FlexibleCharacter "
                "objects can be added."
            )

        self._characters.append(character)

    def remove_character(self, character):
        """Remove a character from the collection."""
        self._characters.remove(character)

    def list_characters(self):
        """Return all characters."""
        return self.characters

    def search_characters(self, name):
        """Find characters whose names contain the search text."""
        query = name.strip().casefold()

        if not query:
            raise ValueError("Enter a name to search for.")

        return [
            character
            for character in self._characters
            if query in character.get_name().casefold()
        ]

    def total_wealth(self):
        """Calculate the combined wealth of all characters."""
        return sum(
            character.get_wealth()
            for character in self._characters
        )

    def save_to_csv(self, filename="sample_characters.csv"):
        """Save all character details to a CSV file."""
        path = Path(filename)
        path.parent.mkdir(parents=True, exist_ok=True)

        temporary_path = path.with_name(path.name + ".tmp")

        try:
            with temporary_path.open(
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=CSV_FIELDS
                )

                writer.writeheader()

                for character in self._characters:
                    details = character.get_details()

                    # Ensure every CSV column is included.
                    row = {
                        field: details.get(field, "")
                        for field in CSV_FIELDS
                    }

                    writer.writerow(row)

            os.replace(temporary_path, path)

        except OSError:
            try:
                if temporary_path.exists():
                    temporary_path.unlink()
            except OSError:
                pass

            raise

        return len(self._characters)

    def load_from_csv(self, filename="sample_characters.csv"):
        """
        Load characters from CSV.

        Every row is validated before replacing the existing collection.
        All independent character fields are passed to character_from_record.
        """
        path = Path(filename)
        loaded = []

        with path.open(
            "r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                raise ValueError(
                    "The CSV file is empty or has no header row."
                )

            missing_columns = set(CSV_FIELDS) - set(reader.fieldnames)

            if missing_columns:
                raise ValueError(
                    "CSV file is missing columns: "
                    + ", ".join(sorted(missing_columns))
                )

            for line_number, row in enumerate(reader, start=2):

                # Skip completely empty rows.
                if not row or all(
                    value is None or not str(value).strip()
                    for value in row.values()
                ):
                    continue

                try:
                    character = character_from_record(row)

                    if not isinstance(character, Character):
                        raise TypeError(
                            "The CSV record did not create a valid Character."
                        )

                    loaded.append(character)

                except (ValueError, TypeError, KeyError) as error:
                    raise ValueError(
                        f"Problem on CSV row {line_number}: {error}"
                    ) from error

        # Replace existing characters only after every row is valid.
        self._characters = loaded

        return len(loaded)
