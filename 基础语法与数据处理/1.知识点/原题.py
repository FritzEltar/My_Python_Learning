

#计算 5 的阶乘
#1 迭代
def jc(n):
    result = n
    for i in range(1,n):
        result *=i
    return result #用顶格省略了'else'
print(jc(5))

#2 递归
def jc_1(n):
    if n==1:
        return 1
    else:
        return n*jc_1(n-1)
print(jc_1(5))

#父类+子类继承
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


#鸡兔同笼
#i = 鸡 j = 兔 35个头，96只脚
for i in range(1,100):
    for j in range(1,100):
        if i+j==35 and i*2+j*4==96:
            print(i,j)