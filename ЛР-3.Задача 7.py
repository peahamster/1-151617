h=int(input())
m=int(input())
s=int(input())
h1=int(input())
m1=int(input())
s1=int(input())

a=h*3600+m*60+s
b=h1*3600+m1*60+s1
c=b-a

print(c//3600,"ч", c%3600//60, "м", c%60, "с") 