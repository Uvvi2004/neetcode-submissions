class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        points_distance = []

        heapq.heapify(points_distance)
        
        for cord in points:

            x,y = cord[0],cord[1]

            distance = (((-x)**2) + ((-y)**2))**0.5

            heapq.heappush(points_distance, (distance, [x,y]))

        result = []

        for i in range(k):

            dist, cord = heapq.heappop(points_distance)

            result.append(cord)

        return result







        






