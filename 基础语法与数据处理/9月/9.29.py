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

#6 列表 list
#一个字符串(元素）占一个下标，此时的下标与字符串本身的特征无关
list =['1','2','3','4','5']
print(list)

#6.1 类型
#<class'list'>
print(type(list))

#6.2 长度 len
#计算一个列表内的元素总数
print(len(list))

#7.1 append 添加(单个元素
list.append('6')
print(list)

#7.2 extend 追加(添加多个元素
list.extend(['7','8','9'])
print(list)

#7.3 insert 插入(在两个相邻元素内添加元素
#数下标。在1和2之间插入一个元素，1为0，2为1，新元素取代2，新元素=1

list.insert(1,'10')
print(list)

#7.4 改
#数下标，改具体元素
list[8]='8.2'
print(list)

#7.5 删 remove+pop
#remove删除具体的元素，pop删除下标对应的元素
list.remove('7')
print(list)
list.pop(3)

#8.1 index 查询
#查元素，得下标
print(list.index('2'))

#8.2 count 统计
#查元素，得元素数量
print(list.count('2'))

#作业 2
#1.定义list
#2.添加 星际
#3.追加一组游戏 DNF.CF.CDF
#4.在王者和和平中插入战锤
#5.把王者改成LOL
#6.删除和平（pop
#7.用remove删除魔兽
#8.查班长
list1 = ['魔兽世界','王者荣耀','和平精英','永劫无间']
print(list1)

list1.append('星际')
print(list1)

list1.extend(['DNF','CF','CDF'])
print(list1)

list1.insert(2,'战锤')
print(list1)

list1[1]='LOL'
print(list1)

list1.pop(3)
print(list1)

list1.remove('魔兽世界')
print(list1)

print(list.count('monitor'))
