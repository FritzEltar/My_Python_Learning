#匿名函数 lambda
#不能有return
#无参或一至多参

# 无参
a = lambda :'我爱python'
print(a)

# 有参
b = lambda x:x**2+1
print(b,5)

# 生成器
d = lambda x:[i for i in x if i%2==0]
print(d[2,3,6,7,34,18,37,100,101])

# 排序
fruits =['lemon','orange','banana','apple']
#根据字符串长度进行初排序
fruits.sort(key= lambda x:len(x))
print(fruits)
#长度（字数）相同时根据列表的下标再排列

