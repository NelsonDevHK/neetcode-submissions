class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frq = {}
        left,res = 0,0
        tmp = k
        for right in range(len(s)):
            frq[s[right]] = frq.get(s[right], 0) + 1
            
            while right - left + 1 - max(frq.values()) > k:
                frq[s[left]] -= 1
                left += 1
            res = max(res,right - left + 1)

        return res
