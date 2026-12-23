import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        stones = [-i for i in stones]
        heapq.heapify(stones)
        
        while len(stones) > 1:

            big1 = heapq.heappop(stones)
            big2 = heapq.heappop(stones)

            if -big1 > -big2:
                heapq.heappush(stones, big1-big2)
        
        if stones:
            return -stones[0]
        else:
            return 0

        