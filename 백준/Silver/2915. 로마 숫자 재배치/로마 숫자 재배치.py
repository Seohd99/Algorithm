import sys
from collections import Counter

inp = Counter(sys.stdin.readline().strip())

ol = [ 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX']
tl = ['X', 'XX', 'XXX', 'XL', 'L', 'LX', 'LXX', 'LXXX', 'XC']
dic = {0 : ''}

for i in range(1,10):
    dic[i] = ol[i-1]
    dic[i*10] = tl[i-1]
    
roma = {}

for i in range(1, 100):
    roma[i] = dic[i//10*10] + dic[i%10]
    if Counter(roma[i]) == inp:
        print(roma[i])
        break