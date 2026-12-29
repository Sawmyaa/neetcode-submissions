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