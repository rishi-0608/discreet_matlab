def transitive_closure(n,relations):
    #step 1: initialize matrix
    A=[[0] * n for _ in range(n)]

    #step 2: fill given relations
    for a, b in relations :
        A[a-1][b-1]=1

    #step 3: Warshall's algorithm
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if A[i][k] and A[k][j]:
                    A[i][j]=1

    return A

n=int(input("enter the number of elements: "))
m=int(input("enter the number of parts: "))

relations=[]
print("enter pairs (a b): ")

#----run----
result=transitive_closure(n,relations)

#----output----
print("\nTransitive Closure: ")
for row in result:
    print(*row)