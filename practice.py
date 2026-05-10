'''def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)

n=int(input("enter n:"))
if n<0:
    print("factorial dosent exist")
else:
    print("the factorial of n is",factorial(n))'''

'''def fabinocci(n):
    if n<=1:
        return n
    else:
        return (fabinocci(n-1)+fabinocci(n-2))
n=int(input("enter n:"))
if n<=0:
    print("enter a +ve number")
else:
    for i in range (n):
        print(fabinocci(i),end=" ")'''

'''def hcf(max,min):
    if min==0:
        return max
    else:
        return hcf(min,max%min)
a=int(input("enter a:"))
b=int(input("enter b:"))
if(a>b):
    max=a
    min=b
else:
    min=a
    max=b
print("gcd of a and b is",hcf(max,min))'''


'''def power(base,exp):
    if exp==0:
        return 1
    elif exp>0:
        return base*power(base,exp-1)
    else:
        return(1/power(base,-exp))
    
base=int(input("enter base:"))
exp=int(input("enter exp:"))
print("exp val is",power(base,exp))'''


#(pv~q)->p^q
'''results=[]
def conjunction(p,q):
    return p and q
def disjunction(p,q):
    return p or q
def implication(p,q):
    return not p or q
values=[True,False]
print("p\tq\t~q\t(pv~q)\tp^q\t(pv~q)->p^q")
for p in values:
    for q in values:
        a=not q
        b=disjunction(p,a)
        c= conjunction(p,q)
        d=implication(b,c)
        print(f"{p}\t{q}\t{a}\t{b}\t{c}\t{d}\t")
        results.append(d)
if all(results):
    print("tautology")
elif not any(results):
    print("contradiction")
else:
    print("contingency")'''

    #(pv~q)->p^q
'''results=[]
def disjunction(p,q):
    return p or q
def conjunction(p,q):
    return p and q
def implication(p,q):
    return not p or q
print("p\t q\t ~q\t pv~q\t p^q\t (pv~q)=> p^q")
values=[True,False]
for p in values:
    for q in values:
        a=not q
        b=disjunction(p,a)
        c=conjunction(p,q)
        d=implication(b,c)
        print(f"{p}\t {q}\t {a}\t {b}\t {c}\t {d}")
        results.append(d)
if all(results):
    print("tautology")
elif not any(results):
    print("contradiction")
else:
    print("contingency")'''


#Xor

# def xor(p,q):
#     return (not p and q) or (not q and p)
# values=[True,False]
# print("p\tq\tp+q")
# for p in values:
#     for q in values:
#         print(f"{p}\t{q}\t",xor(p,q))
# print()

#1+3+5+....+(2n-1) = n^2 
# def lhs(n):
#     return sum(range(1,2*n,2))
# def rhs(n):
#     return n*n
# n=int(input("enter the maximum number of n: "))
# print("\n base n=1 ")
# if lhs(1)==rhs(1):
#     print(True)
# else:
#     print("False")

# print("\ninductive step")
# for k in range(1,n):
#     if lhs(k)==rhs(k) and lhs(k+1)==rhs(k+1):
#         print(f"True for k= {k} => True for k+1= {k+1}")
#     else:
#         print(f"Failed for k= {k}")
    

    