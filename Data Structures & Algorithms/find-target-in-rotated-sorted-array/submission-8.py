class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0 , len(nums) - 1

        if len(nums) == 0: return -1
        
        while l < r:
            mid = (l + r) // 2

            if nums[mid] == target:
                return mid
            
            if nums[l] <= nums[mid]:
                if nums[l] <= target < nums[mid]:# check sorted on left arr
                    r = mid
                else:
                    l = mid + 1
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid
        #print(f"mid = {mid} ,left = {l} ,right = {r}")
        return -1 if nums[l] != target else l