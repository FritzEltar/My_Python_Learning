#格式化
#Fn plus Insert,改写模式恢复
#1
# %s字符串 %d整数 %f浮点数
from tkinter.font import names

print('您好，我叫%s，今年%d岁，来自%s' % ('FritzEltar',4111,'Benetil'))
#2 % plus format
#2_1
print('陈奕迅%d演唱会%s将在%d月%d日举办' % (2025,'北京站',7,11))
#2_1
print('陈奕迅{}演唱会{}将在{}月{}日举办' .format(2025,'北京站',7,11))

#3 下标
#python中的下标从0开始
#name =’abcdef‘ a=0,d=3
#切片
# 语法[起始:结束:步长]，区间:前闭后开
name = '--My name is Eason--'
print(name[13:18])
print(name[10:11])
print(name[2:9:3])