class Solution:
    def encode(self, strs: list[str]) -> str:
        result = ""                    # | ""

        for word in strs:              # | "Hi"        then "Code"
            result += str(len(word)) + "#" + word
                                       # | "2#Hi"      then "2#Hi4#Code"

        return result                  # | "2#Hi4#Code"

    def decode(self, s: str) -> list[str]:
        result = []                    # | []
        i = 0                          # | 0

        while i < len(s):              # | 0<10 Yes    4<10 Yes
            j = s.index("#", i)        # | 1           5
            length = int(s[i:j])       # | 2           4
            start = j + 1              # | 2           6
            end = start + length       # | 4           10
            result.append(s[start:end])
                                       # | ["Hi"]      ["Hi","Code"]
            i = end                    # | 4           10

        return result                  # | ["Hi","Code"]

# Time:  O(n + m)
#   encode: visits each word once and copies its characters
#   decode: reads each length and "#", and copies each word once
# Space: O(n + m)
#   encoded string / result list holds all characters and words
# n = total characters, m = number of strings

"""
Round 1, i = 0

while i < len(s):           # 0 < 10 -> Yes
j = s.index("#", i)         # first "#" from position 0 is at 1
length = int(s[i:j])        # s[0:1] = "2" -> 2
start = j + 1               # 1 + 1 = 2   (where "H" is)
end = start + length        # 2 + 2 = 4

s[2:4] is "Hi". Then i = end, so i becomes 4.

Round 2, i = 4

while i < len(s):           # 4 < 10 -> Yes
j = s.index("#", i)         # first "#" from position 4 is at 5
length = int(s[i:j])        # s[4:5] = "4" -> 4
start = j + 1               # 5 + 1 = 6   (where "C" is)
end = start + length        # 6 + 4 = 10

s[6:10] is "Code". Then i becomes 10, and 10 < 10 is False, so the loop stops.
"""