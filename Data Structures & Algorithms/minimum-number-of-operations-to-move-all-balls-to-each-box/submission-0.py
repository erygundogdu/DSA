class Solution:
    def minOperations(self, boxes: str) -> List[int]:

        dct = {}
        for i in range(len(boxes)):
            dct[i] = boxes[i]
        n = len(boxes)
        answer = [0] * len(boxes)
        for j in range(n):
            cnt = 0
            for l in range(0,j):
                if dct[l] == "1":
                    cnt += j-l
            for r in range(n-1,j,-1):
                if dct[r] == "1":
                    cnt += r-j
            answer[j] = cnt
        return answer
                








        