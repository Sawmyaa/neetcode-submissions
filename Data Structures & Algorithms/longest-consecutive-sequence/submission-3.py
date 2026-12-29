class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)      # put numbers in a set    | {1,2,3,4,100,200}
        longest = 0             # best length so far      | 0

        for n in numSet:        # take each number        | 1,2,3,4,100,200
            if n - 1 not in numSet:       # a start?      | Y,N,N,N,Y,Y
                length = 1                # count itself  | 1
                while n + length in numSet:   # next there?
                    length += 1               # count it  | n=1: 2,3,4
                longest = max(longest, length)  # keep best | 4,4,4

        return longest          # final answer            | 4

# Time:  O(n) on average
#   Making the set: O(n)
#   for loop visits each different number once
#   while loop runs only from a start, so it covers each number at most once
#
# Space: O(n)  -> the set stores up to n numbers
# n = length of nums