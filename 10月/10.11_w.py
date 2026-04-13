#1
tuple1 = ('周杰伦','中国台湾',18)
qlx = ['七里香']
tuple2 = list(tuple1) + qlx
print(tuple2)
#2 extend
tuple2.extend(['稻香','听妈妈的话','晴天'])
print(tuple2)
#3 insert
tuple2.insert(6,'兰亭序')
print(tuple2)
#4 replace
tuple2[1] = ('中国')
print(tuple2)
#5
tuple2[2] = ('搁浅')
print(tuple2)
#6 print
print(tuple2[5])
#7 remove
tuple2.remove('兰亭序')
print(tuple2)
#8 pop
tuple2.pop(3)
print(tuple2)
#9
print(tuple2.index('周杰伦'))
#10
sz = [100,120,3.5]
tuple3 = tuple2+sz
print(tuple3)
#11 str 100
tuple3[6] = str(tuple3[6])
print(type(tuple3[6]))
print(tuple3[6])
#12 int 3.5
tuple3[8] = int(tuple3[8])
print(type(tuple3[8]))
print((tuple3[8]))