class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1
        while l <= r:
            mid = (l+r) // 2
            if nums[mid] == target:
                return mid
            # 左半有序
            if nums[l] <= nums[mid]: 
                # target 在左半有序
                if nums[l] <= target < nums[mid]: 
                    r = mid - 1
                # 不在左半有序 就在右半
                else:
                    l = mid + 1
            # 右半有序
            else:
                # target 在右半有序
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                # 不在右半有序 就在左半无序
                else:
                    r = mid - 1
        return -1