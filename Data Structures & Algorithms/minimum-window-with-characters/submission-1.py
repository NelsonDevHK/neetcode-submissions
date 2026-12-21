class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "": return ""

        l = 0
        have = defaultdict(int)
        need = defaultdict(int)
        count = 0
        res = [-1,-1]
        resLen = float("inf")
        for ch in t:
            need[ch] += 1
        need_count = len(need)
        
        for r in range(len(s)):
            c = s[r]
            have[c] = 1+ have.get(c,0)

            if c in need and have[c] == need[c]:
                count += 1
            
            while count == need_count: # the codition make sure we catch the valid window now
                if (r - l  + 1) < resLen:
                    res = [l,r]
                    resLen = r - l + 1

                have[s[l]] -= 1
                
                if s[l] in need and have[s[l]] < need[s[l]]:
                    count -= 1
                l += 1
        l,r = res
        return s[l : r + 1] if resLen != float("inf") else ""
