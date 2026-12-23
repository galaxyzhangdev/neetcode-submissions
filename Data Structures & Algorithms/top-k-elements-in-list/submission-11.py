class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for n in nums:
            count[n] += 1
        count_sorted = sorted(count, key=count.get, reverse=True)
        return count_sorted[:k]