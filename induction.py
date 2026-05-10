#induction code1
# Mathematical Induction 
# 1+2+....+n = n(n+1)/2 
def LHS(n): 
    return sum(range(1,n+1)) 
def RHS(n): 
    return n*(n+1)//2 
n = int(input("Enter maximum n : ")) 
print("\nBase Case (n = 1) : ") 
 
if LHS(1)==RHS(1): 
    print("True") 
else : 
    print("False") 
print("\nInductive Step :") 
for k in range(1,n): 
    if LHS(k) == RHS(k) and LHS(k+1) == RHS(k+1): 
        print(f"True for k = {k} => True for k+1 = {k+1}") 
    else : 
        print(f"Failed at k = {k}")

#induction code2
# Mathematical Induction 
# 1+3+5+....+(2n-1) = n^2 
def LHS(n): 
    return sum(range(1,2*n,2)) 
def RHS(n): 
    return n*n 
n = int(input("Enter maximum n : ")) 
print("\nBase Case (n = 1) : ") 
 
if LHS(1)==RHS(1): 
    print("True") 
else : 
    print("False") 
print("\nInductive Step :") 
for k in range(1,n): 
    if LHS(k) == RHS(k) and LHS(k+1) == RHS(k+1): 
        print(f"True for k = {k} => True for k+1 = {k+1}") 
    else : 
        print(f"Failed at k = {k}")



#1+3+5+....+(2n-1) = n^2 
def lhs(n):
    return sum(range(1,2*n,2))
def rhs(n):
    return n*n
n=int(input("maximun number: "))
print("\nbase n=1")
for k in range(1,n):
    if lhs(k)==rhs(k) and lhs(k+1)==rhs(k+1):
        print(f"True for k= {k} => True for k= {k+1}")
    else:
        print(f"Failed at k= {k}")