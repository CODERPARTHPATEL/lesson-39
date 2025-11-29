class student:
    grade = 9
    name = 'parth'

    def introduction(self):
        print('hi am a student')

    def details(self):
        print('my name is',self.name)
        print('i study in grade',self.grade)

ob = student()
ob.introduction()
ob.details()
ob.introduction()
