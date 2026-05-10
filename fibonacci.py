'''def fibo(n):
    if n<=1:
        return n
    else:
        return(fibo(n-1)+fibo(n-2))

n=int(input("enter a number/term:"))

#check if the number of terms is valid 
if n<=0:
    print("Enter a positive number")
else:
    print("Fibonacci sequence is: ")
    for i in range(n):
        print(fibo(i),end="")'''
'''print("DISJUNCTION:")   
values=[True,False]
print("p\t q\t pvq")
for p in values:
    for q in values:
        print(f"{p}\t {q}\t {p or q}")


print("DISJUNCTION using DEF:")
def disjunction(p,q):
    return p or q
print("p\t q\t pvq ")
for p in [True,False]:
    for q in [True,False]:
        a=disjunction(p,q)
        print(f"{p}\t {q}\t {p or q}")'''

'''print("NEGATION:")

values=[True,False]
print("p\t ~p")
for p in values:
    print(f"{p}\t {not p}")


print("NEGATION using DEF:")
def negation(p):
    return not p
print("p\t ~p")
for p in [True,False]:
    a=negation(p)
    print(f"{p}\t {not p}")'''

'''print("CONJUCTION:")
values=[True,False]
print("p\t q\t p^q")
for p in values:
    for q in values:
        print(f"{p}\t {q}\t {p and q}")


print("CONJUNCTION using DEF:")
def conjunction(p,q):
    return p and q
print("p\t q\t p^q ")
for p in [True,False]:
    for q in [True,False]:
        a=conjunction(p,q)
        print(f"{p}\t {q}\t {p and q}")'''

'''print("IMPLICATION")
values=[True,False]
print("p\t q\t p=>q")
for p in values:
    for q in values:
        print(f"{p}\t {q}\t {not p or q}")


print("IMPLICATION using DEF:")
def implication(p,q):
    return not p or q
print("p\t q\t p=>q ")
for p in [True,False]:
    for q in [True,False]:
        a=implication(p,q)
        print(f"{p}\t {q}\t {not p or q}")'''

#exclusive , bijuctionalwhats
