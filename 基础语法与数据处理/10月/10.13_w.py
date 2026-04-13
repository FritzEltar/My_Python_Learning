#字典
# Fn+insert改变键入模式


dict1 = {'Eltar':4111,'Tallarntasio':2100,'Melopyair':19,'Hesse':5000,'Noeverst':35,'Copieur':18}

#2 输出特定键
print(dict1)
a = dict1.keys()
ab = list(a)
print(ab[2])
#输出特定值
print(dict1['Melopyair'])
print(dict1['Tallarntasio'])
#3
dict1['Eltar'] = 300
print(dict1)

#4 get
print(dict1.get('Tallarntasio'))
#5
print(dict1.get('Ortlich',26))

#6 setdefault
dict1.setdefault('Petral',18)
print(dict1)

#7
dict1.clear()
print(dict1)

#8
dict2 = dict1.fromkeys (['福州大学','厦门大学','华侨大学'],520)
print(dict2)
#9
dict3 = {'集美大学':500,'厦门理工':400}
print(dict3)
#10
dict2.update(dict3)
print(dict2)
#11
print(dict3.get('厦门理工'))
#11
c = dict2.keys()
cd = list(c)
cd[3] = '集美大学诚毅学院'
print(cd)

dict3['集美大学'] = 6666
print(dict3)

print(dict3.values())