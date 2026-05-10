'''#(pv~q)=> p^q

def disjunction(p,q):
    return p or q

def conjunction(p,q):
    return p and q

def implication(p,q):
    return not p or q
print("p\t q\t ~q\t pV~q\t p^q\t (pV~q)=>p^q")
values=[True,False]
for p in values:
    for q in values:
        a=not q
        b=disjunction(p,a)
        c=conjunction (p,q)
        d=implication(b,c)
        print(f"{p}\t{q}\t{a}\t{b}\t{c}\t{d}")
'''
#((p->q)^(q->))->(p->r)
#~(pVq)<=>(~p^~q)
#(p^q^(q->r))V(p->r)
'''do the given questions as homework'''