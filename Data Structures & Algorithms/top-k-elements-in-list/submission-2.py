class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        pairs = []
        for num in count:
            pairs.append([count[num], num])
        pairs.sort(reverse=True)

        result = []
        for i in range(k):
            result.append(pairs[i][1])
        return result   

# Time Complexity: O(n log n) in the worst case
#   Counting: O(n)
#   Making pairs: O(u)
#   Sorting: O(u log u)   <- the costliest step when most numbers differ
#   Taking top k: O(k)
#
# Space Complexity: O(n) in the worst case
#   count and pairs store u items, result stores k items
#
# n = length of nums, u = different numbers (k <= u <= n)
# Quick revision: COUNT -> SORT -> TAKE k

"""
Step 1: count each number

python3
count = {}               # empty dictionary          | {}

for num in nums:         # take one number at a time
    if num in count:     # already counted?
        count[num] += 1  # yes: add 1
    else:
        count[num] = 1   # no: start at 1
num	already there?	count
1	No	{1:1}
1	Yes	{1:2}
1	Yes	{1:3}
2	No	{1:3, 2:1}
2	Yes	{1:3, 2:2}
3	No	{1:3, 2:2, 3:1}

Step 2: make pairs and sort them

python3
pairs = []                           # []

for num in count:                    # num: 1, then 2, then 3
    pairs.append([count[num], num])  # [[3,1]]
                                     # [[3,1], [2,2]]
                                     # [[3,1], [2,2], [1,3]]

pairs.sort(reverse=True)             # biggest count first
                                     # [[3,1], [2,2], [1,3]]

We need pairs because we sort by count but still have to remember which number had that count.

Step 3: take the first k numbers

python3
result = []                     # []

for i in range(k):              # i = 0, then 1
    result.append(pairs[i][1])  # i=0: pairs[0][1] = 1 -> [1]
                                # i=1: pairs[1][1] = 2 -> [1, 2]

return result                   # [1, 2]
"""