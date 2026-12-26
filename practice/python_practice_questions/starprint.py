n = int(input())
for i in range(n+1):
        if n > 2:
            print(" "*(i-2) + (i-2)*"*")
        else :
            print("*" * i)