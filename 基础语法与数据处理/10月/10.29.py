q1 = eval(input('交通卡余额：'))
q2 = 0
q3 = 0
if q1>45 :
    q2 = q1+1
    while q1<q2 :
        q5 =q2/45
        q6 = q1-45
        q7 = q6*q5
        print('您可以乘%d次顺风车.'%(q5))
        break

elif q1 < 45 or q1 != 0:
    q2 = 45
    q3 = q2 - q1
    print('余额不足,至少还需%d元' % (q3))
else :
    print(',,')

q8 = input('是否乘一次车?(yes/no):')
if q1>45 :
   if q8.lower()=='yes' :
            print('乘车,当前余额为%d'%(q6))
   elif q8.lower()=='no' :
            print('祝您日后出行愉快')
   else :
            print('请输入 yes 或 no')
