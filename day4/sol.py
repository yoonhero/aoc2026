def check(code, L, d):
    pattern=code[:d]
    for k in range(d, L, d):
        for i in range(d):
            p=pattern[i]
            s=code[k+i]
            if s=="?" or p==s: continue
            if p=="?": pattern[i]=s
            else: return False
    return True

def solve(code):
    L=len(code)
    code+="?"*L
    for dd in range(L):
        if check(code,L,dd+1): break
    return dd+1

with open("input.txt") as f:
    lines = f.read().splitlines()
#inputs=[list(s) for s in lines]
print(solve(list("".join(lines))))
