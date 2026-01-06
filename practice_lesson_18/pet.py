from abc import ABC, abstractmethod


class Pet(ABC):
    def __init__(self, name, species,id_number, birth_year=None, owner_name=None, owner_phone=None):
        self.name = name
        self.species = species
        self.birth_year = birth_year
        self.id_number = id_number
        self.owner_name = owner_name
        self.owner_phone = owner_phone

    @abstractmethod
    def current_location(self):
        pass

    def current_location(self):
        raise NotImplementedError("Subclasses must implement this method")

    def make_sound(self):
        raise NotImplementedError("Subclasses must implement this method")

    def get_info(self):
        info = f"Name: {self.name}, Species: {self.species}, ID Number: {self.id_number}"
        if self.birth_year:
            info += f", Birth Year: {self.birth_year}"
        if self.owner_name:
            info += f", Owner Name: {self.owner_name}"
        if self.owner_phone:
            info += f", Owner Phone: {self.owner_phone}"
        return info