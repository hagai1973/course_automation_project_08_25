from pet import Pet


class Cat(Pet):
    def __init__(self, name, species, id_number, birth_year=None, owner_name=None, owner_phone=None):
        super().__init__(name, species, id_number, birth_year, owner_name, owner_phone)


    def make_sound(self):
        return "Meow"

    def current_location(self):
        return "Cat is at home"