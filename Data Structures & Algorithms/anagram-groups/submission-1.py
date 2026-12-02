class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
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