# Tautology 
# ((p->q)^(q->r))->(p->r) 
values = [True , False] 
results = [] 
def implies(p,q):
    return (not p) or q 
print("p \tq \t r\t Result") 
print("-"*30) 
for p in values : 
    for q in values: 
        for r in values: 
            a = implies(p,q) 
            b = implies(q,r) 
            c=implies(p,r) 
            d=a and b 
            result=implies(d,c) 
            
            print(f"{p}\t{q}\t{r}\t{result}") 
 
print("\nConclusion") 
if all(results): 
    print("It is a TAUTOLOGY") 
elif not any(results): 
    print("It is a CONTRADICTION") 
else : 
    print("It is a CONTINGENCY") 
 
 
# (p->q )^ (p->r) 
# (p->q) ^ (p^-q)