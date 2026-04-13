demo = 'My name is Jay'

#1
#find 寻找 | 在字符串当中程序返回的对应最开始的下标，如果不在，程序返回 ’-1‘
print(demo)
print(demo.find('Jay'))#返回 1 的下标
print(demo.find('JJ'))

#join
print('520'.join(demo))

#大小写 | lower-小写/upper-大写
print(demo.lower())
print(demo.upper())

#replace 替换
print(demo.replace('Jay','陈祺烨'))

#split 切割
print(demo.split('n',1))

#2
#list 列表
list1 = ['瑞幸','古茗','蜜雪冰城','茶巢','陈文鼎']
print(list1)

#type
print(type(list1))

#len
print(len(list1))

#append 增加一个元素
list1.append('霸王茶姬')
print(list1)

#extend 追加多个元素
list1.extend(['茶百道','一点点','喜茶'])

#insert 插入
list1.insert(1,'星巴克')
print(list1)

#remove 删除(删元素)
list1.remove('茶百道')
print(list1)
#del 删除整个列表
#clear 清除列表所有内容
#list1.clear()
#print(list1)

print(list1)
#pop(删下标)
list1.pop(3)
print(list1)

#index 查询
print(list1.index('古茗'))

#in
print('古茗' in list1)
#在 'True', 不在 'False'

#count 统计
print(list1.count('古茗'))



list2 = [2,12,1,35,100,56,78]

#排序
list2.sort() #从小到大
print(list2)
list2.reverse()
print(list2) #从大到小

