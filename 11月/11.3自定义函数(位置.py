
#1 全位置
def Str(a,b,c):
    print('我是',a,'人类',b,'，我喜欢上',c,'的课。')
Str('爱学习','Eltar','Python')

def Str2(a,b,c):
    return''.join((c,b,a))
print(Str2('Python的课','我喜欢上','我是爱学习的人类，',))

def Str2(a,b,c):
    return''.join(('我是',a,'人类',b,'，我喜欢上',c,'的课。'))
print(Str2('爱学习','Eltar','Python'))

#2 全关键字
def Str3(a,b,c):
    print('我是',a,'人类',b,'，我喜欢上',c,'的课。')
Str3(a='爱学习',b='Eltar',c='Python')


#3 半位置，半关键字
def Str4(a,b,c):
    print('我是',a,'人类',b,'，我喜欢上',c,'的课。')
Str3('爱学习','Eltar',c='Python')

#4 默认参数
def Str5(a='爱学习',b='Eltar',c='Python'):
    print('我是',a,'人类',b,'，我喜欢上',c,'的课。')
Str5()

def Str2(a,b='Eltar',c='Python'):
    return''.join(('我是',a,'人类',b,'，我喜欢上',c,'的课。'))
print(Str2('爱学习'))