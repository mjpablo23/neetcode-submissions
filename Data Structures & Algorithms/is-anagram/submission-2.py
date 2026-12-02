class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
            
        counts1=defaultdict(int)
        counts2=defaultdict(int)
        for c in s:
            counts1[c] += 1
        for c in t:
            counts2[c] += 1 
        
        for c in s:
            if c not in counts2 or counts1[c] != counts2[c]:
                return False
        return True 
