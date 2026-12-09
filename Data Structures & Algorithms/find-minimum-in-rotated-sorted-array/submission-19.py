class Solution:
    def findMin(self, nums: List[int]) -> int:
        # 中间和右边比，中间大，min在右边，中间小，min在中间或者左边
        l, r = 0, len(nums)-1

        while l < r:
            m = (l+r)//2
            if nums[m] > nums[r]: 
                l = m + 1
            else:
                r = m
        return nums[l]