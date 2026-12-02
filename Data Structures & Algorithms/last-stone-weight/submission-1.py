import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        stones = [-s for s in stones]

        heapq.heapify(stones)

        while len(stones) > 1:

            if len(stones) == 1:
                return -stones[0]

            stone1 = heapq.heappop(stones)

            stone2 = heapq.heappop(stones)

            diff = abs(stone1) - abs(stone2)

            heapq.heappush(stones, -diff)
        
        return -stones[0]

        