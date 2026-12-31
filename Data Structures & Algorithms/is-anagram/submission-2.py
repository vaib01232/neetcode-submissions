class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = dict()
        s2 = dict()

        for i in s:
            s1[i] = s1.get(i,0)+1
        
        for i in t:
            s2[i] = s2.get(i,0)+1

        return s1==s2