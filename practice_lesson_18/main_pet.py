from pet import Pet
from cat import Cat
from dog import Dog


def main():
    # Create instances of Pet



    cat_1 = Cat("Mitzi", "Cat", "C6785151", 2015, "Alice Johnson", "555-6789")
    dog_1 = Dog("Rex", "Dog", "D54321", 2017, "Bob Brown", "555-4321")
    print(f"Rex sound is: {dog_1.make_sound()}")


    print(f"Mitzi sound is: {cat_1.make_sound()}")



if __name__ == "__main__":
    main()