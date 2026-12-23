class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        track_s = {}

        track_t = {}

        for i in s:
            if i in track_s:
                track_s[i] += 1
            else:
                track_s[i] = 1

        for j in t:
            if j in track_t:
                track_t[j] += 1
            else:
                track_t[j] = 1
        
        if track_s == track_t:
            return True

        return False