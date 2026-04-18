class Job:
    def __init__(self):
        self.salary = 30

class Student:
    def __init__(self):
        self.money = 50
        self.job = Job()

    def act(self):
        if self.money < 30:
            print("Працює")
            self.money += self.job.salary
        else:
            print("Відпочиває")
            self.money -= 10


s = Student()

for i in range(5):
    print("Гроші:", s.money)
    s.act()