
import calendar
import time

#1

a = eval(input('起始年份：'))
b = eval(input('结束年份：'))
d = b+1
leap_years = [i for i in range(a,d)
   if(i%4==0 and i%100!=0) or (i%400==0)]
print('闰年分别是：')
print(leap_years)

print('闰年个数为：%d'%(calendar.leapdays(a,b)))

#2
a1 = eval(input('年份：'))
b1 = eval(input('月份：'))
print(calendar.month(a1,b1))
def a(a1,b1):
    month_calendar = calendar.monthcalendar(a1,b1)
    for week in month_calendar:
        for i,day in enumerate(week):
            if i==1 :
                return i
    return None
wn = a(a1,b1)
print(f'一号是星期{wn}')

#3
import random
fruits = ['apple','banana','orange','strawberry','mango']
rd = random.choice(fruits)
print(f'随机到的水果：{rd}')

sl = random.sample(fruits,3)
print(sl)
sl2 = random.choices(fruits,k=4)
print(sl2)