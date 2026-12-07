def avaz_con():
    str1=input("yek str vard con: ")
    print("man mitonm ye chizeto ye chiz dicge tabfil conam")
    motechaiar=input("chizi ce micgad avaz she: ")
    mtdabil=input("chizi ce micgad beshe: ")
    str1=str1.replace(f'{motechaiar}',f'{mtdabil}')
    print(str1)
zohreh=0
def sort(): 
    n1=[]
    n1.append(int(input("namber(1/5): ")))
    n1.append(int(input("namber(2/5): ")))
    n1.append(int(input("namber(3/5): ")))
    n1.append(int(input("namber(4/5): ")))
    n1.append(int(input("namber(5/5): ")))
    n1.sort()
    print(n1)

def brd(a:str):
    print(a,end='')
import random
import time
import os
 
def miangin():
    zohreh=0
    www=int(input("chand bar miangin: "))
    while(zohreh<www):
        w=0
        n1=[]
        tedad=int(input("tedad bede: "))
        for t in range(tedad):
            w=w+1
            n1.append(int(input(f"namber({w}/{tedad}): ")))
        print(f"avg={(sum(n1))/tedad}")
        zohreh=zohreh+1
    
def meno():
    while(True):
        print("-----------------------------------------------------")
        print("1.miangin giri")
        print("2.motab kardan chand adad")
        print("3.tabfil chizi dar matn ziaf be chiz dicar")
        print("4.Exit")
        print("-----------------------------------------------------")
        zxx=int(input("Yek gozine ra entekhab konid: "))
        if zxx==1:
            miangin() 
        if zxx ==2:
            sort()
        if zxx==3: 
            avaz_con()
        if zxx == 4: 
            break
        

letters = ""
for i in range(ord('A'), ord('Z') + 1):
    letters += chr(i)
for i in range(ord('a'), ord('z') + 1):
    letters += chr(i)
for i in range(ord('0'), ord('9') + 1):
    letters += chr(i)
letters+='!@#$%^&*'
t=int(input('tedad ragham: '))
q=''
for ooo in range(t):
    q+=(random.choice(letters))
print(f"password: {q}")
time.sleep(3)
os.system("cls")
time.sleep(3)
z = 0
while z <= 3:
    bara = input("pleze enter psvord: ")

    if bara == q:
        print("dorost bod dar hal vorod")
        z=5
        meno()
    else:
        z=z + 1
        print(" ramz eshtebah ast")
    