class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)                  # 4
        left = [1] * n                 # [1,1,1,1]
        right = [1] * n                # [1,1,1,1]

        for i in range(1, n):          # i = 1, 2, 3
            left[i] = left[i-1] * nums[i-1]
                               # [1,1,2,6]

        for i in range(n-2, -1, -1):   # i = 2, 1, 0
            right[i] = right[i+1] * nums[i+1]
                               # [24,12,4,1]

        answer = []
        for i in range(n):             # i = 0, 1, 2, 3
            answer.append(left[i] * right[i])
                               # [24,12,8,6]

        return answer
# Time:  O(n)  -> three separate loops (about 3n steps)
# Space: O(n)  -> left and right lists store n items each
# n = length of nums
        