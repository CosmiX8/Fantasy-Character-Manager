#Character classes for the Fantasy Character Manager.

VALID_RACES = ("Elf", "Dwarf", "Human")
VALID_ROLES = ("Warrior", "Mage")
VALID_WEAPONS = ("Sword", "Axe")
VALID_ARMOURS = ("Chainmail", "Plate")
VALID_SPELLS = ("Fireball", "Lightning")


class Character:
    """Base class containing attributes shared by all characters."""

    def __init__(self, name, race, role, skill, wealth):
        self.set_name(name)
        self.set_race(race)
        self.set_role(role)
        self.set_skill(skill)
        self.set_wealth(wealth)

    def get_name(self):
        return self.__name

    def set_name(self, name):
        if not isinstance(name, str):
            raise ValueError("Character name must be text.")

        name = name.strip()

        if (
            not name
            or not any(ch.isalpha() for ch in name)
            or not all(
                ch.isalpha() or ch.isspace() or ch in "'-"
                for ch in name
            )
        ):
            raise ValueError(
                "Enter a valid name using letters, spaces, apostrophes or hyphens."
            )

        self.__name = name

    def get_race(self):
        return self.__race

    def set_race(self, race):
        if not isinstance(race, str):
            raise ValueError("Race must be text.")

        race = race.strip().title()

        if race not in VALID_RACES:
            raise ValueError("Race must be Elf, Dwarf or Human.")

        self.__race = race

    def get_role(self):
        return self.__role

    def set_role(self, role):
        if not isinstance(role, str):
            raise ValueError("Role must be text.")

        role = role.strip().title()

        if role not in VALID_ROLES:
            raise ValueError("Role must be Warrior or Mage.")

        self.__role = role

    def get_skill(self):
        return self.__skill

    def set_skill(self, skill):
        if type(skill) is not int or not 1 <= skill <= 5:
            raise ValueError("Skill level must be a whole number from 1 to 5.")

        self.__skill = skill

    def get_wealth(self):
        return self.__wealth

    def set_wealth(self, wealth):
        if type(wealth) is not int or wealth < 0:
            raise ValueError("Wealth must be a non-negative whole number.")

        self.__wealth = wealth

    def get_details(self):
        return {
            "name": self.get_name(),
            "race": self.get_race(),
            "role": self.get_role(),
            "skill": self.get_skill(),
            "wealth": self.get_wealth(),
            "weapon": "",
            "armour": "",
            "spell": "",
            "mana_points": "",
        }

    def display(self):
        return (
            f"Name: {self.get_name()} | Race: {self.get_race()} | "
            f"Role: {self.get_role()} | Skill: {self.get_skill()} | "
            f"Wealth: {self.get_wealth()} gold"
        )


class Warrior(Character):
    """Traditional Warrior with weapon and armour."""

    def __init__(self, name, race, skill, wealth, weapon, armour):
        super().__init__(name, race, "Warrior", skill, wealth)
        self.set_weapon(weapon)
        self.set_armour(armour)

    def get_weapon(self):
        return self.__weapon

    def set_weapon(self, weapon):
        if not isinstance(weapon, str):
            raise ValueError("Weapon must be text.")

        weapon = weapon.strip().title()

        if weapon not in VALID_WEAPONS:
            raise ValueError("Weapon must be Sword or Axe.")

        self.__weapon = weapon

    def get_armour(self):
        return self.__armour

    def set_armour(self, armour):
        if not isinstance(armour, str):
            raise ValueError("Armour must be text.")

        armour = armour.strip().title()

        if armour not in VALID_ARMOURS:
            raise ValueError("Armour must be Chainmail or Plate.")

        self.__armour = armour

    def get_details(self):
        details = super().get_details()
        details.update({
            "weapon": self.get_weapon(),
            "armour": self.get_armour(),
        })
        return details

    def display(self):
        return (
            f"{super().display()} | Weapon: {self.get_weapon()} | "
            f"Armour: {self.get_armour()}"
        )


class Mage(Character):
    """Traditional Mage with spell and mana attributes."""

    def __init__(self, name, race, skill, wealth, spell, mana_points):
        super().__init__(name, race, "Mage", skill, wealth)
        self.set_spell(spell)
        self.set_mana_points(mana_points)

    def get_spell(self):
        return self.__spell

    def set_spell(self, spell):
        if not isinstance(spell, str):
            raise ValueError("Spell must be text.")

        spell = spell.strip().title()

        if spell not in VALID_SPELLS:
            raise ValueError("Spell must be Fireball or Lightning.")

        self.__spell = spell

    def get_mana_points(self):
        return self.__mana_points

    def set_mana_points(self, mana_points):
        if type(mana_points) is not int or not 0 <= mana_points <= 100:
            raise ValueError(
                "Mana points must be a whole number from 0 to 100."
            )

        self.__mana_points = mana_points

    def get_details(self):
        details = super().get_details()
        details.update({
            "spell": self.get_spell(),
            "mana_points": self.get_mana_points(),
        })
        return details

    def display(self):
        return (
            f"{super().display()} | Spell: {self.get_spell()} | "
            f"Mana: {self.get_mana_points()}"
        )


class FlexibleCharacter(Character):
    """
    Character whose weapon, armour, spell and mana can be selected
    independently of the character's role.
    """

    def __init__(
        self,
        name,
        race,
        role,
        skill,
        wealth,
        weapon="",
        armour="",
        spell="",
        mana_points=""
    ):
        super().__init__(name, race, role, skill, wealth)

        self.set_weapon(weapon)
        self.set_armour(armour)
        self.set_spell(spell)
        self.set_mana_points(mana_points)

    def get_weapon(self):
        return self.__weapon

    def set_weapon(self, weapon):
        if not isinstance(weapon, str):
            raise ValueError("Weapon must be text.")

        weapon = weapon.strip().title()

        if weapon and weapon not in VALID_WEAPONS:
            raise ValueError("Weapon must be Sword or Axe.")

        self.__weapon = weapon

    def get_armour(self):
        return self.__armour

    def set_armour(self, armour):
        if not isinstance(armour, str):
            raise ValueError("Armour must be text.")

        armour = armour.strip().title()

        if armour and armour not in VALID_ARMOURS:
            raise ValueError("Armour must be Chainmail or Plate.")

        self.__armour = armour

    def get_spell(self):
        return self.__spell

    def set_spell(self, spell):
        if not isinstance(spell, str):
            raise ValueError("Spell must be text.")

        spell = spell.strip().title()

        if spell and spell not in VALID_SPELLS:
            raise ValueError("Spell must be Fireball or Lightning.")

        self.__spell = spell

    def get_mana_points(self):
        return self.__mana_points

    def set_mana_points(self, mana_points):
        if mana_points == "" or mana_points is None:
            self.__mana_points = ""
            return

        if isinstance(mana_points, str):
            if not mana_points.strip():
                self.__mana_points = ""
                return

            try:
                mana_points = int(mana_points)
            except ValueError:
                raise ValueError("Mana points must be a whole number.")

        if type(mana_points) is not int or not 0 <= mana_points <= 100:
            raise ValueError(
                "Mana points must be a whole number from 0 to 100."
            )

        self.__mana_points = mana_points

    def get_details(self):
        return {
            "name": self.get_name(),
            "race": self.get_race(),
            "role": self.get_role(),
            "skill": self.get_skill(),
            "wealth": self.get_wealth(),
            "weapon": self.get_weapon(),
            "armour": self.get_armour(),
            "spell": self.get_spell(),
            "mana_points": self.get_mana_points(),
        }

    def display(self):
        return (
            f"{super().display()} | "
            f"Weapon: {self.get_weapon() or 'None'} | "
            f"Armour: {self.get_armour() or 'None'} | "
            f"Spell: {self.get_spell() or 'None'} | "
            f"Mana: {self.get_mana_points() if self.get_mana_points() != '' else 'None'}"
        )


def character_from_record(record):
#Rebuilding a character from a CSV record, preserving every field

    required = ("name", "race", "role", "skill", "wealth")

    if not isinstance(record, dict):
        raise ValueError("Character record must be a dictionary.")

    if any(key not in record for key in required):
        raise ValueError("A character record is missing required columns.")

    try:
        name = record["name"]
        race = record["race"]
        role = record["role"].strip().title()
        skill = int(record["skill"])
        wealth = int(record["wealth"])

        weapon = record.get("weapon") or ""
        armour = record.get("armour") or ""
        spell = record.get("spell") or ""
        mana_points = record.get("mana_points") or ""

        # Always restore the independent fields.
        return FlexibleCharacter(
            name=name,
            race=race,
            role=role,
            skill=skill,
            wealth=wealth,
            weapon=weapon,
            armour=armour,
            spell=spell,
            mana_points=mana_points,
        )

    except (TypeError, AttributeError, KeyError, ValueError) as error:
        raise ValueError(
            f"Invalid character record: {error}"
        ) from error
