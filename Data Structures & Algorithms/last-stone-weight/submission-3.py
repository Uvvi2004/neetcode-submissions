import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        stones = [-i for i in stones]
        
        while len(stones) > 1:

            heapq.heapify(stones)

            big1 = stones.pop(0)

            heapq.heapify(stones)

            big2 = stones.pop(0)

            if -big1 > -big2:
                stones.append(big1-big2)
        
        if stones:
            return -stones[0]
        else:
            return 0

        