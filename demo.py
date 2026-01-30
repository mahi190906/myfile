
Age=i"""nt(input("Enter Age: "))
if Age > 0 and Age<12:
    print("They are child.")
elif Age >= 13 and Age<=19:
    print("They are Teenager.")
elif Age >= 20 and Age <= 64:
    print("They are Adult.")
else :
    print("They are senior citizen.")
"""
"""   
deffyramid(n):
 +  for i in range(1, n + 1):

        for j in range(n - i):
            print(" ", end="")v l,

        for k in range(1, 2*i):
            print("*", end="")
        print()
"""
n=4
for i in range(1,n+1):
        print('*' * i)