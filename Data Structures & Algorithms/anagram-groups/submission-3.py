class Solution:
    # solution 2
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = {}
        for s in strs:
            counts = self.getAnagramDict(s)
            t = tuple(counts)
            if t in mp: # and self.isAnagram(mp[t][0],s):
                mp[t].append(s)
            else:
                mp[t] = [s]
        return list(mp.values())

    def getAnagramDict(self, s):
        counts = [0] * 26
        for c in s:
            counts[ord(c) - ord('a')] += 1
        return counts
    

    # solution 1, 12-2-26
    def groupAnagrams0(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(int)
        for s in strs:
            ss = "".join(sorted(s))
            if ss in mp:
                mp[ss].append(s)
            else:
                mp[ss] = [s]
        return list(mp.values())
            # self.isAnagram(s, )

    def isAnagram(self, s1, s2):
        mp1 = defaultdict(int)
        mp2 = defaultdict(int)
        for c in s1:
            mp1[c] += 1
        for c in s2:
            mp2[c] += 1
        return mp1 == mp2