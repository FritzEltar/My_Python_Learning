#ctrl+shift改输入法
#集合


#1 add
set1 = {'厦门大学','集美大学','华侨大学',100}
set1.add('厦门理工')
print(set1)
#2 remove
set1.remove('华侨大学')
print(set1)
#3 new set
set2 = {'香港理工','清华大学','北京大学','厦门大学',100}
print(set2)
#4
print(set1&set2)
#5
print(set1|set2)
#6
print(set1-set2)
#7
list2 =list(set1)
list2.append('华天学院')
print(list2)
#8
list2[3] =  '集大诚毅'
print(list2)
#9
list2.discard('集美大学')
#10
print('厦门大学' in list1)

