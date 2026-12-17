n=4
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        print('*', end="")
    print(" ")

print("-------------------------")

n=2
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        print("*", end="")
    print(" ")

print("-----------------------")


n=4
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print("*",end=" ")
    print(" ")

print("---------------------------")


n=5
for i in range(1,n+1,1):
    for j in range(1,n-i+1,1):
        print("*",end=" ")
    print("")
    

print("---------------------------")


n=5
for i in range(1,n+1,1):
    for j in range(1,i+(i-1)+1,1):
        print("*", end=" ")
    print("")

print("---------------------------")

n=5
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print(j, end=" ")
    print(" ")

print("---------------------------")


n=5
for i in range(1,n+1,1):
    for j in range(1,(n-i)+2,1):
        print('*', end=" ")
    print(" ")

print("----------------------------")




n=5
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print(i, end=" ")
    print(" ")

print("--------------------------")


n=5
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print('+', end=" ")
    for k in range(1,(n-i)+2,1):
        print("-", end="")
    print(" ")

print("-----------------------")


n=5
for i in range(1,n+1,1):
    for j in range(1,(n-i)+2,1):
        print(" ", end="")
    for j in range(1,i+1,1):
        print("+", end=" ")
    print(" ")

print("-----------------------")


n=5
for i in range(1,n+1,1):
    for j in range(1,(i-1)+1,1):
        print("", end=" ")
    for j in range(1,(n-i)+1,1):
        print("*", end=" ")
    print(" ")

print("-----------------")



n=5
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print(j, end=" ")
    print("")


print("------------------")



n=5
for i in range(1,n+1,1):
    for j in range(1,(n-i+2),1):
        print(j, end="")
    print("")

print('----------------')

n=5
for i in range(1,n+1,1):
    for j in range(1,(n-i+2),1):
        print(n-i+1, end="")
    print("")

print("---------------------")

n=5
num=1
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print(num, end="")
        num+=1
    print("")

print("---------------------")

n=5
for i in range(1,n+1,1):
    for j in range(1,(n-i+2),1):
        print(" " , end="")
    for j in range(1,(i)+(i-1)+1,1):
        print(i, end="")
    print("")

print("-----------------")

n=5
for i in range(1,n+1,1):
    
    for j in range(1,i+1,1):
        print("*", end=" ")
    for j in range(1,(n-i)+(n-i)+1,1):
        print(" " , end="")
    for j in range(1,(n-i)+(n-i)+1,1):
            print(" " , end="")
    for j in range(1,i+1,1):
        print("*", end=" ")
    print("")

print("-------------------------")



n=5
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print("*", end=" ")
    print(" ")

n=4  
for i in range(1,n+1,1):
    for j in range(1,(n-i)+2,1):
        print("*",end=" ")
    print(" ")

print("--------------------")

n=5
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print("*", end="")
    print("")
n=4
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print(" ", end="")
    for j in range(1,(n-i)+2,1):
        print("*", end="")
    print("")

print("------------------")

n=6
for i in range(1,n+1,1):
    for j in range(1,(n-i)+2,1):
        print(" ", end=" ")
    for j in range(1,i+1,1):
        print('*', end=" ")
    print(" ")
n=6
for i in range(1,n+1,1):
    for j in range(1,i+1,1):
        print(' ', end=" ")
    for j in range(1,(n-i)+2,1):
        print("*", end=" ")
    print(" ")

print("----------------")

#boundary patterns:

n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==1 or i==n or j==1 or j==n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print("")


print("---------------")


#regular diagonal
n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==j:
            print("*", end=" ") 
        else:
            print("-", end=" ")
    print("")

print("----------------")

#cross diagonal

n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i+j==n+1:
            print("*", end=" ")
        else:
            print("-", end=" ")
    print("")

print("------------------")
#triangle patterns;

n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if j==1 or i==j or i==n:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print(" ")


print("----------------------")
n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==1 or j==n or i==j:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print(" ")


print("-----------------")

n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==1 or j==1 or i+j==n+1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print(" ")

print("----------------------")

n=5
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i==n or j==n or i+j==n+1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print(" ")

print("----------------")


#hollow diamond

n=9
for i in range(1,n+1,1):
    for j in range(1,n+1,1):
        if i+j==n+1-4 or i==j-4 or i+j==n+1+4 or i==j+4:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print(" ")

