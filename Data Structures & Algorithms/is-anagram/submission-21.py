class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        counts = {}
        for sLetter in s:
            if sLetter not in counts:
                counts[sLetter] = 1
            else:
                counts[sLetter] += 1
        for tLetter in t:
            if tLetter in counts and counts[tLetter] > 0:
                counts[tLetter] -= 1
            else:
                return False
        return True