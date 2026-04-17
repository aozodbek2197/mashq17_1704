# 1-mashq
from collections import deque

nums = [1,3,-1,-3,5,3,6,7]
k = 3

dq = deque()
res = []

for i in range(len(nums)):
    while dq and dq[0] < i-k+1:
        dq.popleft()
    while dq and nums[dq[-1]] < nums[i]:
        dq.pop()
    dq.append(i)
    if i >= k-1:
        res.append(nums[dq[0]])

print(res)
# 2-mashq
from collections import Counter

s = "ADOBECODEBANC"
t = "ABC"

need = Counter(t)
window = {}

have = 0
need_count = len(need)
l = 0
res = ""

for r in range(len(s)):
    c = s[r]
    window[c] = window.get(c,0)+1
    
    if c in need and window[c] == need[c]:
        have += 1
    
    while have == need_count:
        if res == "" or (r-l+1) < len(res):
            res = s[l:r+1]
        
        window[s[l]] -= 1
        if s[l] in need and window[s[l]] < need[s[l]]:
            have -= 1
        l += 1

print(res)
# 3-mashq
from collections import Counter

s = "ADOBECODEBANC"
t = "ABC"

need = Counter(t)
window = {}

have = 0
need_count = len(need)
l = 0
res = ""

for r in range(len(s)):
    c = s[r]
    window[c] = window.get(c,0)+1
    
    if c in need and window[c] == need[c]:
        have += 1
    
    while have == need_count:
        if res == "" or (r-l+1) < len(res):
            res = s[l:r+1]
        
        window[s[l]] -= 1
        if s[l] in need and window[s[l]] < need[s[l]]:
            have -= 1
        l += 1

print(res)
# 4-mashq
import bisect

nums = [10,9,2,5,3,7,101,18]

dp = []

for n in nums:
    i = bisect.bisect_left(dp, n)
    if i == len(dp):
        dp.append(n)
    else:
        dp[i] = n

print(len(dp))
# 5-mashq
def clone(node, visited={}):
    if not node:
        return None
    if node in visited:
        return visited[node]
    
    copy = Node(node.val)
    visited[node] = copy
    
    for nei in node.neighbors:
        copy.neighbors.append(clone(nei))
    
    return copy
