tuple1 = ('1','2',3) #可以同时包含str,d

#1.1 type 类型
print(type(tuple1))
#1.2 len  长度
print(len(tuple1))
#tuple不能直接改变，目前所学的所有改动都是基于’类型转换‘进行的

#1 append 添加单个元素
#效果等于列表中 append 的操作
tuple1 = ('周杰伦','中国台湾',18)
qlx = ['七里香']
tuple2 = list(tuple1) + qlx
print(tuple2)

#2 extend 添加一列元素
tuple2.extend(['稻香','听妈妈的话','晴天'])
print(tuple2)

#3 insert 在某个下标插入元素
tuple2.insert(6,'兰亭序')
print(tuple2)

#4 replace 替换
tuple2[1] = ('中国')
print(tuple2)

#5
tuple2[2] = ('搁浅')
print(tuple2)

#6 print 直接输出元组中 选中的下标 的元素
print(tuple2[5])

#7 remove
tuple2.remove('兰亭序')
print(tuple2)
#8 pop
tuple2.pop(3)
print(tuple2)

#9 查询
#9.1 index 查询元素，得下标
print(tuple2.index('周杰伦'))
#9.2 in 查找
print('1'in tuple1)
#元素在列表中时，显示为 true ，否则为 false

#10 append
sz = [100,120,3.5]
tuple3 = tuple2+sz
print(tuple3)

#强转数据类型
#11 str 100
tuple3[6] = str(tuple3[6])
print(type(tuple3[6]))
print(tuple3[6])
#12 int 3.5
tuple3[8] = int(tuple3[8])
print(type(tuple3[8]))
print((tuple3[8]))