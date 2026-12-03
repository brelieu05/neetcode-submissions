class Solution:
    
    def __init__(self):
        self.alphabet = {}

    def isAnagram(self, s: str, t: str) -> bool:
        for i in range(0, 26):
            self.alphabet[chr(ord('a') + i)] = 0
            
        # this would be in a while loop for while the chunks of letters come in
        self.increment(s)
        self.decrement(t)

        return self.check()

    def increment(self, stream1 : str) -> None:
        for c in stream1:
            self.alphabet[c] += 1

    def decrement(self, stream2: str) -> None:
        for c in stream2:
            self.alphabet[c] -= 1

    def check(self) -> bool:
        for v in self.alphabet.values():
            if v != 0:
                return False
        return True

