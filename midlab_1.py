
#Question 1
def conjunction(p,q):
    return p and q
def implication(p,q):
    return (not p) or q
def biImplication(p,q):
    return (not p or q)and (not q and p)

values=[True,False]
print("p\tq\tr\t~r\tp->q\tq->r\tp->~r\t(p->q ^ q->r)\t((p->q ^ q->r))<->(p->~r)")
for p in values:
    for q in values:
        for r in values:
            a=not r
            b=implication(p,q)
            c=implication(q,r)
            d=implication(p,a)
            e=conjunction(b,c)
            f=biImplication(e,d)
            print(f"{p}\t{q}\t{r}\t{a}\t{b}\t{c}\t{d}\t{e}\t\t\t{f}")


#Question 2
def factorial(n):
    if n==0:
        return 1
    else:
        return n*factorial(n-1)

n=int(input("enter a value:"))
if n<0:
    print("factorial doesnot exists")
else:
    for i in range(n):
        print(f"the factorial of {i} is {factorial(i)}\n")
