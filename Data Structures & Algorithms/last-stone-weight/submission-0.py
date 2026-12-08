class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        import heapq 
        stones_new = [-s for s in stones]
        heapq.heapify(stones_new)
        while stones_new:
            if len(stones_new) == 1:
                return -stones_new[0]
            x = -heapq.heappop(stones_new)
            y = -heapq.heappop(stones_new)
            if x == y:
                continue
            if x < y:
                heapq.heappush(stones_new,x-y)
            if x > y:
                heapq.heappush(stones_new,y-x)
        return 0

        