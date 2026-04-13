#i = 鸡 j = 兔 35个头，96只脚
for i in range(1,100):
    for j in range(1,100):
        if i+j==35 and i*2+j*4==96:
            print(i,j)