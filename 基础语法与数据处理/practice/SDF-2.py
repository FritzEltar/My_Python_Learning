def Sun(a):
    print('白天')
def Ni(b):
    print('晚上')
def Noon(c):
    print('中午')



time = eval(input('时间参数(0-100)：'))
if time >= 60 and time <= 100:
    Sun(a=60) and Sun(a=100)

elif time <= 40 and time!=0 :
    Ni(b=49)

elif time>=50 and time<60 :
    Noon(c=54)