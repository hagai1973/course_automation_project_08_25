from pet import Pet


class Dog(Pet):
    def __init__(self, name, species, id_number, birth_year=None, owner_name=None, owner_phone=None):
        super().__init__(name, species, id_number, birth_year, owner_name, owner_phone)


    def make_sound(self):
        return "Hav Hav"

    def current_location(self):
        return "Dog is at the park"