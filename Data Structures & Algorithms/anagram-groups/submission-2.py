class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)          # dictionary; a new key starts with []

        for s in strs:                   # take one word, e.g. "tea"
            sortedS = ''.join(sorted(s)) # sorted() gives ['a','e','t']
                                 # ''.join() makes it "aet"

            res[sortedS].append(s)       # add "tea" to the list under "aet"

        return list(res.values())        # return only the groups, not the keys