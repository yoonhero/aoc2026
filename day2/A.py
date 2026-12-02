pattern='roygbv'
stoi={s:i for i,s in enumerate(pattern)};t,j=0,0
ll=[stoi[l] for l in open("input.txt").read().strip()]
#ll.sort(key=lambda i: -6 if i==0 else -i)
#more simple way is to change pattern to become "oygbvr"... actually no need to run a loop!
print(ll)
for i in ll:
    if j>=i:t+=1
    j=i
print(6*t+j)
