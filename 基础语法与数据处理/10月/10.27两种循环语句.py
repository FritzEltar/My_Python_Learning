#1 循环结构语句 while
'''
i = 0
while i<10000:
    print(i)
    i+=1
'''
#只要while语句的条件为True，一直执行。
'''
i = 0
while i<80 :
    print('XX%d'%(i+1))
    i = i+1
'''

#求1~100的累计和
'''
i = 0
i2 = 0
while i<=100 :
    i2 = i2+i
    i+=1
    print(i2)
'''
#1~100偶数的累计和
'''
i3 = 0
i4 = 0
while i3<=100:
    i3 = i3+1
    if i3%2==0:
        i4 = i4+i3
    print(i4)
'''
#i3在while内的条件可以置于if后，老师教的

#2 for循环
#2_1 遍历
'''
l1 = [1,2,3,4]
for i in l1 :
    print(i)
l2 ='Eason'

for i2 in l2 :
    print(i2)
'''
#2_2range 函数
#range(起始：终止(实际运行至前一位):步长(默认为1)
'''
for i in range(1,10,1):
    print(i)
'''
#Break
#1_1 continue
'''
i =0
for i in range(1,100,2) :
    if i == 7 :
        continue
    print(i)
    '''
#con.会抽出if指定的某一条件得数。
#1,2,3,4 组成多少种互不相同的数，且统计排列总数
l1 = []
for i in range(1,5) :
    for j in range(1,5) :
        for k in range (1,5) :
            if i!=j and j!=k and i!=k :
                l2=[]
                l2.append(i)
                l2.append(j)
                l2.append(k)
                l1.append(l2)
print(l1)
print(len(l1))



