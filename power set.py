import math;

def powerset(set,Setsize):

    powersetsize= (int)(math.pow(2,Setsize))
    inner=0
    outer=0

    for outer in range(0,powersetsize):
        for inner in range(0,Setsize):
            if (outer & (1 << inner)) > 0:
                print(set[inner],end="")
        print("")
Setsize=int(input("enter the size of the set:"))
set=[]
for i in range(0,Setsize):
    var=int(input("enter the element of the set:"))
    set.append(var)
print("the power set is:")
powerset(set,Setsize)