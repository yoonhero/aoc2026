lines=open("input.txt").read().splitlines()
h, w=len(lines), len(lines[0])
big= [int(c=="#") for c in "".join(lines)]
big = int("".join(map(str,big)),2)

import sys

#print(str(bin(grid)))

#def mask(x,y,length):
#    a=x+y*h
#    b=x+y*h+length-1
#    c=x+(y+length-1)*h
#    d=x+(y+length-1)*h+length-1
#    return (1<<a)+(1<<b)+(1<<c)+(1<<d)
#re=0
#for length in range(2,w+1):
#    for x in range(0,w-length+1):
#        for y in range(0,w-length+1):
#            m=mask(x,y,length)
#            if (big&m)==m: re+=1
#print(re)

total = 0
grid = map(lambda x: x.replace("#","1").replace(".","0"),lines)
rows = list(map(lambda x: int(x,2), grid))
for length in range(1, h):
    for y in range(h-length):
        common = rows[y]&rows[y+length]
        total += ((common >> length)&common).bit_count()
print(total)
