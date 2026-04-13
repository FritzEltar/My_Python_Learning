#lambda
#1 无参
a = lambda:'我爱python'
print(a())
#2 有参
b = lambda x:x**2+1
print(b(5))
c = lambda x,y:x+y
print(c(2,3))
#3 生成器
d = lambda x:[]