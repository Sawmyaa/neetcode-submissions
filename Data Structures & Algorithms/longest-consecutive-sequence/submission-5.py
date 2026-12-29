class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numSet = set(nums)        # store numbers for fast search | {100,4,200,1,3,2}
        longest = 0               # best length so far          | 0

        for n in numSet:            # take numbers in given order | 100,4,200,1,3,2

            if n-1 not in numSet: # nothing before n? it's a start
                                  # | 100:Y  4:N  200:Y  1:Y  3:N  2:N

                length = 0        # new count for this run      | 0

                while (n+length) in numSet:  # is this number present?
                                  # | 100: 100✅ 101❌
                                  # | 200: 200✅ 201❌
                                  # | 1:   1✅ 2✅ 3✅ 4✅ 5❌

                    length += 1   # yes, so count it
                                  # | 100: 1
                                  # | 200: 1
                                  # | 1:   1→2→3→4

                    longest = max(length, longest)  # keep the bigger one
                                  # | 100: 1
                                  # | 200: 1
                                  # | 1:   1→2→3→4

        return longest            # longest run is 1,2,3,4      | 4