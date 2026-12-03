class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphabet = {}
        for i in range(0, 26):
            alphabet[chr(ord('a') + i)] = 0

        for c in s:
            alphabet[c] += 1

        for c in t:
            alphabet[c] -= 1

        for v in alphabet.values():
            if v != 0:
                return False
        return True
        
