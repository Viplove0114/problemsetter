# run_03.py -- Qwen attempt 3 (incorrect)
# Uses greedy matching and naive local budget split; may produce crossing bridges.
import sys
data = sys.stdin.read().split()
n = int(data[0]); M = int(data[1])
h = list(map(int, data[2:]))
# naive: for each possible pair compute marginal gain per increment and pick best pairs without enforcing non-crossing strictly
pairs = []
for i in range(n):
    for j in range(i+1,n):
        base = min(h[i],h[j])*(j-i)
        pairs.append((base, i, j))
pairs.sort(reverse=True)
used = [False]*n
rem = M
total = 0
for base,i,j in pairs:
    if used[i] or used[j]: continue
    # allocate increments greedily to the smaller endpoint until equal
    if h[i] < h[j]:
        need = min(rem, h[j]-h[i])
        h[i] += need; rem -= need
    else:
        need = min(rem, h[i]-h[j])
        h[j] += need; rem -= need
    total += min(h[i],h[j])*(j-i)
    used[i]=used[j]=True
print(total)
