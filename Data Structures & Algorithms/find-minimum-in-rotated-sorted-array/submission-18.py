class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        res = nums[0]
        while l < r: # until l == r
            mid = (l+r)//2
            if nums[mid] > nums[r]: # smallest at the right side
                l = mid + 1
            else:
                r = mid # smalest at the mid or left side
        return nums[l]
