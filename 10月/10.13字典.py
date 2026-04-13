#字典
#用 键-值 存储（Key-Value）
dict1 = { 'a':18,'b':19}
#          key  value

#1 fromkeys 快速填充
adict = dict1.fromkeys({'a','b','c'},20)
#a=20 b=20 c=20  将值赋予所有键

#2 get 访问
#  2.1
print(adict.get('a',100)) #'a'=20
#访问的键已有旧值，输出原来的旧值
#约等于 print(adict.get('a'))

print(adict.get('f',10086)) #'f' = 10086
#访问不存在的键，输出新定义的值

#  2.2输出特定键/值
a = dict1.keys() #列出字典内的所有键
b = list(a)      #强转为可调用列表

#2.2.1+2.2 未验证，略
#  2.2.1 键
#print(dict1['a']) #求下标，得对应键
#  2.2.2 值
#print(dict1['a']) #求键，得对应值

#3 setdefault 添加（约等于 append
adict.setdefault('d',100)
#    在末尾添加值（单个
print(adict)

#4 改(与list相关操作相同，强行赋值

#  4.1 改变键值
adict['b'] = 9999
print(adict)

#  4.2 改变键
# ! dict 与 tuple 一样，无法直接改变已有值
c = dict1.keys()
d = list(c)
d[2] = 'e' #(要改变的元素的下标)
print(d)

#  4.3 改变值
dict1['a'] = 2
print(dict1)

#dict 转为 list,再用对应方法修改

#5 只打印键/值
#  5.1 打印所有key
print(adict.keys())
#  5.2 打印所有value
print(adict.values())

#6 update 追加新字典 (extend
bdict = {'e':666,'f':888}
adict.update(bdict)
print(adict)

#7 items 以列表形式返回元组（键值对
print(adict.items())
