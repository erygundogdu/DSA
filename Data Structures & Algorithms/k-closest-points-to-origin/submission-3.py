class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        

        import heapq
        import math

       

        dst = []
    
        for p in points:
            distance = p[0]**2 + p[1]**2
            heapq.heappush(dst,(-distance,p))
            if k<len(dst):
                heapq.heappop(dst)
        return [p1 for _,p1 in dst]

        



            
            
        