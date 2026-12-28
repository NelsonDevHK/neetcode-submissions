class Solution:
    def findMin(self, nums: List[int]) -> int:
        l,r = 0 , len(nums) - 1
        res = float("inf")
        if len(nums) == 1: return nums[0]
        if nums[r] > nums[l]: return nums[l]
        while l < r:
            mid = (l + r) // 2
            #print(f"position before: mid = {mid}, l = {l} , r = {r} ,res = {res}")
            if nums[mid] >= nums[l]:
                res = min(res,nums[l])
                l = mid + 1
            else:
                res = min(res,nums[mid])
                r = mid
            #print(f"position after: mid = {mid}, l = {l} , r = {r} ,res = {res}")
        return min(res, nums[l])