
class Student:
    def __init__(self, name, house):    # instance method
        if not name:
            raise ValueError("Missing Name")
        self.name = name
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"

# getter
    @property
    def house(self):
        return self._house # gets some attribute
# setter
    @house.setter
    def house(self, house):
        if house not in ["Gryffindor", "Hufflepuf", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid House")
        self._house = house # sets some attribute

                       
# special method

def main():
    student = get_students()
    print(student)

def get_students():
    name = input("Name: ")
    house = input("House: ")
    return Student(name, house)



if __name__ == "__main__":
    main()


# variable = attributes or instance varibale swhen inside class
# methdos in python inside classes

