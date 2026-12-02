import collections;import functools;print(functools.reduce(lambda x,y:int(x)*int(y[0]),(collections.Counter(open("input.txt").read().split("\n"))).most_common(3),1))

# astra?
# from math import*
# a=[*map(int,open('input.txt'))]
# print(prod(sorted({*a},key=a.count)[:3]))
