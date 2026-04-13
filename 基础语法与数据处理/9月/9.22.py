#0
from operator import truediv

print('helloworld')

#1
name = ('My name is Eltar')
address = ('Benetil')
age = 4111
print(name)
print(address)
print(age)
'''
print(name, address, age)
'''
# - rules of variable name：
#<1> Andy != andy
#<2> false if '12name'
#    true  if 'name12','name_1'
#<3> include number,letter,'_'
#<4> cannot named as any keyword of python

#2 - name = input('any question')
#    print(name)
#    Run:    any question: answer
#            answer
#
tel = input('Enter your tel number:')
print(tel)
qqmail = input('Enter your qq mail number:')
print(qqmail)
num1 = 10
num2 = 5
print(num1+num2,num1-num2,num1*num2,num1/num2)

#3 - 数的类型
# 字符串 str   e.g. 'any words'
# 整型   int   e.g. 1,10,100,1000
# 长整型  long e.g. 较大的整数
# 浮点型 float e.g. 1.1, .1, 1.
# 复数   complex e.g  1+2j, 1.1+2.2j
#  - 单行注释 #  多行注释 ‘ ‘ ‘
#  - 字符串： [name = 'words']

a = (num1+num2)
b = (num1-num2)
c = (num1*num2)
d = (num1/num2)
print(type(name))
print(type(address))
print(type(age))
print(type(a))
print(type(b))
print(type(c))
print(type(d))