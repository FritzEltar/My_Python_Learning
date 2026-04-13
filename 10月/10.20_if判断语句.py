#if 判断语句
#代码缩进 4 个 空格 / 1 个 Tab键

#1 if else
#elif必须与if同时使用

eltar = eval(input('Eltar’s age:'))
if eltar>4111 or eltar==4111 :
             print('True')
# '>' 与 '=' 可以并为'>='
#eltar>=4111
else :
    print('False')

#2 if elif else

eltar = eval(input('Eltar’s age?:'))
if eltar>4111 and eltar>4200 :
    print('Close，but too much.')
    print('try it again.')

elif eltar>4111 and eltar<4150 :
    print('That‘s very close,keep going.')

elif eltar>4500 :
    print('Well,Are you Sure?')

elif eltar<4111 and eltar :
    print('Close,but too ')

