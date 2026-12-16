def check_triplet(a,b,c):
    return a**2 + b**2 == c**2

def solver(s):
    for a in range(1,s):
        for b in range(a+1,s):
            c = s-a-b
            if check_triplet(a,b,c):
                print(a,b,c,a*b*c)
                return
    raise "No solution found"

solver(1000)