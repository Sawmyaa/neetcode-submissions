class Solution:
    def isPalindrome(self, s: str) -> bool:

        clean = ""
        for ch in s:
            if ch.isalnum():
                clean = clean + ch.lower()
        
        reverse = ""
        for ch in clean:
            reverse = ch + reverse
            
        return clean == reverse

# Time:  O(n²) worst case -> building strings one character at a time
# Space: O(n)             -> clean and reverse
# n = length of s   

"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ""                  # cleaned string            | ""

        for ch in s:                # one character at a time   | A, b, ",", " ", a

            # isalnum() is a string method (called with a dot)
            # True for a letter or number, False for space/punctuation
            if ch.isalnum():        #                           | Y, Y, N, N, Y
                clean += ch.lower() # add in lowercase          | a → ab → aba

        reverse = ""                # reversed string           | ""

        for ch in clean:            # go through clean          | a, b, a
            reverse = ch + reverse  # new char goes in FRONT    | a → ba → aba

        return clean == reverse     # same both ways?           | "aba" == "aba" → True

# Time:  O(n²) worst case -> building strings one character at a time
# Space: O(n)             -> clean and reverse
# n = length of s
"""