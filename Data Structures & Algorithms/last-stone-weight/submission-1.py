import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-s for s in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            y = -heapq.heappop(heap)  # biggest
            x = -heapq.heappop(heap)  # second biggest
            if y != x:
                heapq.heappush(heap, -(y-x))
            
        return -heap[0] if heap else 0

        # 1) build heap
        # 2) while heap has 2+ stones:
        #       pop two
        #       smash
        #       push back diff if needed
        # 3) return result
        pass