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