# [0->4] [/2] [oct] [8] [*7] [1->9] [*6] [bksp] [9]
ops = [
    lambda n: int(str(n).replace("0", "4")),
    lambda n: n//2,
    lambda n: int(str(oct(n))[2:]),
    lambda n: 10*n+8,
    lambda n: n*7,
    lambda n: int(str(n).replace("1", "9")),
    lambda n: n*6,
    lambda n: n//10,
    lambda n: 10*n+9,
 #   lambda n: n
]

#results=set()
#for op in ops:
#    n=op(0)
#    for op in ops:
#        m=op(n)
#        for op in ops:
#            results.add(op(m))
#
# part two - just dfs
from collections import deque
visited = [0]*10000
dfs = deque([0])
visited[0]=1
while dfs:
    k=dfs.pop()
    for op in ops:
        m=op(k)
        if m>9999: continue
        if visited[m]: continue
        visited[m]=1
        dfs.append(m)

print(sum([i for i in range(10000) if visited[i]]))
