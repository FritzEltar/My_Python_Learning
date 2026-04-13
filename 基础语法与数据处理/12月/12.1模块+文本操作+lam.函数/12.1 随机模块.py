#1 随机模块
import random #随机数
# 随机整数
print(random.randint(1,10))
# 随机小数
print(random.random())
# 浮点数范围
print(random.uniform(1,2))
# 打乱数据
#random.shuffle
list1 = [1,2,5,8,9]
random.shuffle(list1)
print(list1)
