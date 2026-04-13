#计算 5 的阶乘
#1 迭代
def jc(n):
    result = n
    for i in range(1,n):
        result *=i
    return result #用顶格省略了'else'
print(jc(5))

#2 递归
def jc_1(n):
    if n==1:
        return 1
    else:
        return n*jc_1(n-1)
print(jc_1(5))