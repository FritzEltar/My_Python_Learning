#递归
#1
def funA():
    print('周杰伦的七里香')
def funB():
    funA()
funB()
#2
def funC(i):
    if i>0:
      print('A')
      i -=1
      funC(i)
funC(10)



