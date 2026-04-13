#打开文件
f = open('战略执行部-第一季角色.txt','w',encoding = 'utf-8')
#写入数据
f.write('''管理层涉及的：
Tellsac
Copieur
Petral
Emilien
Seventh
Helmholtz
''')
#关闭文件
f.close()
f2 = open('战略执行部-第一季角色.txt','r',encoding = 'utf-8')
#print(f2.read()) #读取所有
#print(f2.readline()) #读取第一行
print(f2.readlines()) #读取所有，以列表形式返回

#进行一次要打开一次？
f2 = open('战略执行部-第一季角色.txt','r',encoding = 'utf-8')
f3 = f2.readlines()
print(f3)
#1
f3.append('Melopyair')
print(f3)
#2
f3.pop(2)
print(f3)
#3
f3[2] = '部长'
print(f3)
#4
print(f3[1])
#5
f3.remove('Seventh\n')
print(f3)
#6
print(f3.index('Emilien\n'))
#7
f3.clear()
print(f3)

