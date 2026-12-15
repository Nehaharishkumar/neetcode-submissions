class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        i = 0

        while i < 1:
            if len(s) != len(t):
                return False
            else:
                if sorted(s) == sorted(t):
                    return True
                else:
                    return False
        

        