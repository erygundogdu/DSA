class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        

        import heapq
        import math

        def dist(p):
            return math.sqrt(p[0]**2 + p[1]**2)

        dst = []
    
        for p in points:
            distance = dist(p)
            heapq.heappush(dst,distance)
        st = set()
        for _ in range(k):
            st.add(heapq.heappop(dst))
        res = []
        for p1 in points:
            d = dist(p1)
            if d in st:
                res.append(p1)
        return res 
        



            
            
        