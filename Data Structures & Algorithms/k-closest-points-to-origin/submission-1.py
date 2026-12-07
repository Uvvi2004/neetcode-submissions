class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def distance(p):
            return p[0]**2 + p[1]**2

        def quickselect(start, end):
            if start >= end:
                return 
            
            pivot = points[end]
            small_end = start

            for i in range(start, end):

                if distance(points[i]) < distance(pivot):

                    points[i],points[small_end] = points[small_end], points[i]
                    small_end += 1

            points[end],points[small_end] = points[small_end],points[end]

            if small_end == k-1:
                return
            elif small_end < k-1:
                quickselect(small_end+1, end)
            else:
                quickselect(start, small_end-1)
            
        quickselect(0, len(points)-1)

        return points[:k]