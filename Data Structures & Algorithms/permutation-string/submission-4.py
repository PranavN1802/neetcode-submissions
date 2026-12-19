class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter
        s1Count = Counter(s1)
        window_len = len(s1)
        total_len = len(s2)
        l = 0
        r = window_len
        testCounter = Counter(s2[0:window_len])

        if testCounter == s1Count:
            return True
        
        if window_len > total_len:
            return False
        
        for i in range(window_len, len(s2)):
            testCounter[s2[i]] += 1
            testCounter[s2[l]] -= 1
            l += 1

            if testCounter == s1Count:
                return True

        return False

