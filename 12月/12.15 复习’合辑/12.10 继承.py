#创建类
class Cat():
    #属性
    def __init__(self,name,color='white'):
        self.name = name
        self.color = color
    #方法
    def run(self):
        print('%s正在奔跑'%self.name)
#定义子类
class Bosi(Cat):
    def setNewname(self,newname):
        self.name = newname
    def eat(self):
        print('%s正在吃鱼'%self.name)
#实例化
cat1 = Bosi('花花')
print(cat1.color)
#cat1.setNewname('小橘色')
cat1.run()
cat1.eat()

#作业

class People():
    def __init__(self,name,age=51,height=181):
        self.age = age
        self.height = height
        self.name = name

    def js(self):
        print('%s喜欢健身'%self.name)

class Son(People):
    def SonName(self,sonname):
        self.name = sonname
    def dating(self):
        print('%s喜欢谈恋爱'%self.name)

fat = People('厦门周杰伦')
fat.js()
print(f'{fat.name}的身高是{fat.height}')
#如何先将父类print出来，同时在不增加新定义值的情况下print子类
