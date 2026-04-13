#1 filter
import functools
a = [2,18,9,22,17,24,8,12,27]
result = filter(lambda x:x%2==0,a)
print(a)

#2 map
#1-5的累加和，初始值为1
a2 = [1,2,3,4,5]
result1 = map(lambda x:x%2==0,a2)
print(a2)

#1-5的累加和，不提供初始值为参数
from functools import reduce
result2 = reduce(lambda x,y:x+y,range(1,6))
print(result2)

#3 reduce
a = functools.reduce(lambda x,y:x+y,range(1,6))
print(a)

#4 生成器
jay = [i**2 for i in range(0,10) if i%2==0]
print(jay)

# 对[1,2,3,4,5]中每个元素进行平方运算
b = [x**2 for x in range(1,6) ]
print(b)
l3 = [1,2,3,4,5]
result4 = list(map(lambda x:x**2,l3))

#对[1,3,5,7,9]和[2,4,6,8,10]两个序列的元素以此求和
l1 =[1,3,5,7,9]
l2 =[2,4,6,8,10]
result3 = list(map(lambda x,y:x+y,l1,l2))
print(result3)





