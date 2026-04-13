class car :
    #定义方法
   def move(self):
    print('车在移动')
   def toot(self):
    print('车在飘逸')
    print('道路千万条，安全第一条')
#实例化
BMW = car()
#调用方法
BMW.move()
BMW.toot()
#设置对象属性
BMW.color = 'white'
print(BMW.color)
#创建另一个对象
Audi = car()

