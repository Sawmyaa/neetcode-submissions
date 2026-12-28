class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = [1]*(len(nums))      # answer list          | [1,1,1,1]

        prefix = 1                 # product on the left  | 1
        for i in range(len(nums)):        # left → right  | i = 0, 1, 2, 3
            res[i] = prefix               # save left     | [1,1,2,6]
            prefix = prefix * nums[i]     # add current   | 1, 2, 6, 24

        postfix = 1                # product on the right | 1
        for i in range(len(nums)-1,-1,-1):  # right → left | i = 3, 2, 1, 0
            res[i] = res[i] * postfix     # left × right  | res[3]=6×1=6
                                          #               | res[2]=2×4=8
                                          #               | res[1]=1×12=12
                                          #               | res[0]=1×24=24
            postfix = postfix * nums[i]   # add current   | 4, 12, 24, 24

        return res                 #                      | [24,12,8,6]

# Time:  O(n)  -> two separate loops, n + n
# Space: O(1)  -> extra space, not counting res
# Quick revision: LEFT product first, then multiply by RIGHT product   
        