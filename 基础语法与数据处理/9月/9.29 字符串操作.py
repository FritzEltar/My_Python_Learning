demo = 'My name is Eason'
''
#1 find
print(demo.find('Eason'))
#找到最初的下标，最初=‘E’，结果输出E的下标，结果为11
#如果找不到，结果=‘-1’
print(demo.find('陈奕迅'))

#2.join
print('1'.join(demo))
#join + 切片
#插入切片如上行，先输出demo所数出的下标，再加插入数
#插入切片入下行，输出demo的字符串加插入数，其总和与之对应的下标
print('1'.join(demo)[0:9])
print('1'.join(demo[0:9]))

#3.upper lower 大写，小写
print(demo.lower())
print(demo.upper())
#title：将所有首字母大写
print(demo.title())

#4.replace 替换 replace('old','new')
print(demo.replace('Eason','陈奕迅'))

#5.split 切割 split(‘切割对象’,切割次数
#在切割次数=1时，只切割第一个对象(当存在多个相同对象时
print(demo.split('n',1))
''

#作业1
#demo = ‘We are Family’
#1 切片‘are’
#2 find 'Family'
#3 切片 ‘Fa’
#4 大小写
#5 replace Family>>Chinese
#6 split ‘e’ 1，2，3次

demo1 = 'We are Family'
print(demo1[3:6])
print(demo1.find('Family'))
print(demo1[7:9])
print(demo1.upper())
print(demo1.lower())
print(demo1.replace('Family','Chinese'))
print(demo1.split('e',1))
print(demo1.split('e',2))
print(demo1.split('e',3))

