"""
File Name: entities.py
Authors: Jonathan Walker, Briana Campbell, Isaiah McSwain
Date: 13 Nov 2026

Scope: Create the entities that belong in the dashboard. (Isaiah)

"""


class Client:
    """Stores information about a client and their project requirements."""

    def __init__(self, name, email, phone, requirements, deadline) -> None:
        self.name = name
        self.email = email
        self.phone = phone
        self.requirements = list(requirements)
        self.deadline = deadline
        self.notes: list[str] = []

    def add_requirement(self, requirement: str) -> None:
        """Adds a new requirement for the client if not already present."""
        cleaned = requirement.strip()
        if cleaned and cleaned not in self.requirements:
            self.requirements.append(cleaned)

    def remove_requirement(self, requirement: str) -> None:
        """Removes a requirement from the client."""
        if requirement in self.requirements:
            self.requirements.remove(requirement)

    def add_note(self, note: str) -> None:
        """Stores a developer note meant for the client."""
        cleaned = note.strip()
        if cleaned:
            self.notes.append(cleaned)

    def display_info(self) -> None:
        """Displays the client's information."""
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone}")
        print(f"Deadline: {self.deadline}")
        print("Requirements:")
        for requirement in self.requirements:
            print(f"- {requirement}")

