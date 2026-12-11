class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False
        r={}
        m={}
        for i in ransomNote:
            r[i] = r.get(i,0) + 1
        for i in magazine:
            m[i] = m.get(i,0) + 1
        for ch in r:
            if r[ch] > m.get(ch,0):
                return False
        return True

