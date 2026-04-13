#随机摇奖
#1 dict

import random
num = random.randint(0,4)
def get_num(i):
    ad = {0:'特等奖',1:'一等奖',2:'二等奖',3:'三等奖',4:'四等奖'}
    return ad[i]
print(get_num(num))

#2 set

ad = {'特等奖','一等奖','二等奖','三等奖','四等奖'}
ac = list(ad)
ad = print(ac[0])
