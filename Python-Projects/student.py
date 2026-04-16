class Student:
    """
    A class to represent a student with their name, ID, and energy level.
    """

    def __init__(self, fname, lname, student_id, energy_level=10):
        """
        Initializes the student's information.
        The energy_level defaults to 10 if not provided.
        """
        self.fname = fname
        self.lname = lname
        self.id = student_id
        self.energy_level = energy_level

    def __str__(self):
        """
        Returns a string representation of the student: 'lname: id'
        """
        return f"{self.lname}: {self.id}"

    def greeting(self):
        """
        Prints a friendly greeting from the student.
        """
        print(f"Hi! My name is {self.fname} {self.lname}. Nice to meet you!")

    def take_exam(self):
        """
        Simulates taking an exam by reducing the energy level by 1.
        """
        self.energy_level -= 1

    def get_energy_level(self):
        """
        Returns the current energy level of the student.
        """
        return self.energy_level