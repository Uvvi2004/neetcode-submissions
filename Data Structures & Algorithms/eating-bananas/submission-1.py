class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        piles.sort()
        
        low = 1
        high = piles[-1]

        result = []

        while low <= high:

            mid = (low + high) // 2

            total = 0

            for i in piles:
                
                hours = -(-i//mid)
                total += hours
            
            if total <= h:
                result.append(mid)
            
            if total <= h:
                high = mid - 1
            else:
                low = mid + 1
        
        result.sort()


        return result[0]


            
            

                