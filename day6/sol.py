with open("input.txt") as f:
    lines=f.read().splitlines()

conns = {
    int(line.split("-")[0]):list(map(int,line.split("-")[1].split(","))) for line in lines
}
nodes_name=set()
for k,vs in conns.items():
    nodes_name.add(k)
    for v in vs:
        nodes_name.add(v)
nodes_name=list(nodes_name)
N=len(nodes_name)
L=int(N**0.5)
encode={k:i for i,k in enumerate(nodes_name)}.get
decode={i:k for i,k in enumerate(nodes_name)}.get
encoded_conns = {
    encode(k):list(map(encode,vs)) for k,vs in conns.items()
}

graph = [[] for _ in range(N)]

for k,vs in encoded_conns.items():
    graph[k]+=vs
    for v in vs:
        graph[v].append(k)

i=0
while len(graph[i])!=2:
    i+=1


board = [[0]*L for _ in range(L)]
board[0][0]=i
diag=[i]
for ii in range(2*L-1):
    tmp=[]
    for a,b in zip(diag, diag[1:]):
        # intersection
        for n in graph[a]:
            if n in graph[b]:
                break
        tmp.append(n)
        graph[n].remove(a)
        graph[n].remove(b)
        graph[a].remove(n)
        graph[b].remove(n)
    if ii<L-1:
        first = graph[diag[0]][0]
        last = graph[diag[-1]][-1]
        graph[first].remove(diag[0])
        graph[last].remove(diag[-1])
        tmp = [first]+tmp+[last]
    diag=tmp
    k=0
    for x in range(L):
        y=ii+1-x
        if 0<=y<L and 0<=x<L:
            board[x][y]=diag[k]
            k+=1


#The light with ID 1 goes at coordinates 47,30.
#The light with ID 2 goes at coordinates 29,59.
#The light with ID 3 goes at coordinates 56,35.

coords = [[] for _ in range(N)]
for x,line in enumerate(board):
    for y,n in enumerate(line):
        print(str(decode(n)).rjust(5), end="")
        coords[n]=[x,y]
    print()

print(coords[encode(1)])
print(coords[encode(2)])
print(coords[encode(3)])
print(coords[encode(2026)])
#print(decode(diag[L//2]))
