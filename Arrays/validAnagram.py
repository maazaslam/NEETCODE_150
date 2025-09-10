class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_count, t_count = dict(), dict()
        for idx in range(len(t)):
            if s_count.get(s[idx]):
                s_count[s[idx]] += 1
            else:
                s_count[s[idx]] = 1
            if t_count.get(t[idx]):
                t_count[t[idx]] += 1
            else:
                t_count[t[idx]] = 1
        
        return s_count==t_count