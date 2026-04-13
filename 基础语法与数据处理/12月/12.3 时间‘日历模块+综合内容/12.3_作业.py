import calendar
import time
#1
a = eval(input('起始年份：'))
b = eval(input('结束年份：'))
d = b+1
leap_year = [i for i in range(a,d)
             if(i%4==0 and i%100!=0) or (i%400==0)]
print(f'闰年分别是：{leap_year}')
print('闰年个数为%d'%(calendar.leapdays(a,b)))

#2
a1 = eval(input('输入一个年份：'))
a2 = eval(input('输入一个月份：'))
print(calendar.month(a1,a2))
def a(a1,b1):
    mc = calendar.monthcalendar(a1,a2)
    for week in mc:
        for i,day in enumerate(week):
            if i==1 :
                return i
    return None
mn = a(a1,a2)
print(f'一号是{mn}')

#3
import random
fruits = ['apple','banana','orange','strawberry','mango']
rd = random.choice(fruits)
print(f'fruit:{rd}')

sl = random.sample(fruits,3)
print(sl)
sl2 = random.choices(fruits,k=4)
print(sl2)