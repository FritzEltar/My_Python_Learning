# 定义一个父类
class Person:
    def __init__(self, name, gender):
        self.name = name
        self.gender = gender

# 定义父类的一个行为
    def introduce(self):
        print('My name is', self.name, 'is', self.gender)


class Student(Person):
    # 通过超量将父类的内容加载进子类，且加入新的参数。
    def __init__(self, name, gender, student_id, score):
        super().__init__(name, gender)
        self.name = name
        self.gender = gender
        self.student_id = student_id
        self.score = score
# 红色的行为超量

    def introduce(self):
        print('My name is', self.name, 'is', self.gender, 'student_id is', self.student_id, 'score is', self.score)
# 定义子类的行为进行覆盖


a = Student('周杰伦', '男', '2025001', '100')
a.introduce()
# 运用