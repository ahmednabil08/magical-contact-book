class MagicalContact:
    def __init__(self, name, email, phone_number):
        self.__name = name
        self.__email = email
        self.__phone_number = phone_number
    def get_name(self):
        return self.__name
    def get_email(self):
        return self.__email
    def get_phone_number(self):
        return self.__phone_number
    def set_email(self, new_email):
        self.__email = new_email
    def set_phone_number(self, new_phone_number):
        self.__phone_number = new_phone_number
    def describe(self):
        return f"Name: {self.__name}, Email: {self.__email}, Phone: {self.__phone_number}"
class WizardOrWitch(MagicalContact):
    def __init__(self, name, email, phone_number, wand, house):
        super().__init__(name, email, phone_number)
        valid_houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]
        if house not in valid_houses:
            raise ValueError("Invalid house. Must be Gryffindor, Hufflepuff, Ravenclaw, or Slytherin.")
        required_keys = ["core", "wood", "length"]
        if not all(key in wand for key in required_keys):
            raise ValueError("Wand must have keys: core, wood, length.")
        self.__wand = wand
        self.__house = house
    def get_wand(self):
        return f"{self.__wand['length']}, {self.__wand['wood']}, {self.__wand['core']}"
    def get_house(self):
        return self.__house
    def describe(self):
        return (f"Name: {self.get_name()}, Email: {self.get_email()}, "
                f"Phone: {self.get_phone_number()}, Wand: {self.get_wand()}, "
                f"House: {self.get_house()}")
class MagicalCreature(MagicalContact):
    def __init__(self, name, email, phone_number, species, is_tame):
        super().__init__(name, email, phone_number)
        self.__species = species
        self.__is_tame = is_tame
    def get_species(self):
        return self.__species
    def is_tame(self):
        return self.__is_tame
    def describe(self):
        return (f"Name: {self.get_name()}, Email: {self.get_email()}, "
                f"Phone: {self.get_phone_number()}, Species: {self.get_species()}, "
                f"Tame: {self.is_tame()}")
class MagicalContactBook:
    def __init__(self):
        self.__contacts = []
    def add_contact(self, contact):
        self.__contacts.append(contact)
    def list_contacts(self):
        return [contact.describe() for contact in self.__contacts]
    def find_contact(self, name):
        for item in self.__contacts:
            if item.get_name() == name:
                return item.describe()
        return "Contact not found"