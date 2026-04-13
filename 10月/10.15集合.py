#集合 set
#set 约等于 dict, 但不存储value
#每次运行得出顺序不同的元素集合
aset = {'a','b'}

#1 add 新增 (append
aset.add('c')

#2 remove 删除
aset.remove('b')
#set 中想要删除单个元素只能用remove，其所包含的key没有固定下标

#2.2 clear 清除
aset.clear()

#3 快速填充（fromkeys
bset = set('FE233')
print(bset) # >> {'F','E','2','3'}

#4 交、并、补、差集
#  4.1 交集 &
print(aset&bset)
#  4.2 并集 |
print(aset|bset)
#  4.3 差集
print(aset-bset) #得出aset的值
#  4.4 补集
print((aset|bset)-(aset&bset))
#并集可以同时并3个或以上的集合
#每个运算都可以复合运算
