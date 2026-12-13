class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        import heapq

        mx = []
        for n in nums:
            heapq.heappush(mx, -n)
        
        for _ in range(k):
            elem = -heapq.heappop(mx)
        return elem

        