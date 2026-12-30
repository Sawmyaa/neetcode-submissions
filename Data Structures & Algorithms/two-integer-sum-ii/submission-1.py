class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers)-1

        while l<r:
            total = numbers[l] + numbers[r]

            if total == target:
                return [l+1,r+1]
            elif total < target:
                l+=1
            else:
                r-=1  

# Time:  O(n)  -> each step moves l or r once, so at most n-1 steps
# Space: O(1)  -> only l, r and total are stored
# n = length of numbers
 
"""
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l = 0                      # | l = 0
        r = len(numbers) - 1       # | r = 4 - 1 = 3

        while l < r:               # | R1: 0<3   R2: 0<2   R3: 0<1

            total = numbers[l] + numbers[r]
                                   # | R1: numbers[0] + numbers[3] = 2 + 15 = 17
                                   # | R2: numbers[0] + numbers[2] = 2 + 11 = 13
                                   # | R3: numbers[0] + numbers[1] = 2 + 7  = 9

            if total == target:    # | R1: 17==9 No   R2: 13==9 No   R3: 9==9 Yes
                return [l+1, r+1]  # | R3: [0+1, 1+1] = [1, 2]

            elif total < target:   # | R1: 17<9 No    R2: 13<9 No
                l += 1             # | not run

            else:                  # | R1 and R2: sum is too big
                r -= 1             # | R1: r = 3 - 1 = 2
                                   # | R2: r = 2 - 1 = 1
"""     
        