class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        seen = {}

        for coordinates in points:
            x = coordinates[0]
            y = coordinates[1]

            distance = (x**2 + y**2)**0.5

            if distance not in seen:
                seen[distance] = [coordinates]
            else:
                seen[distance].append(coordinates)

        result = []

        for distance in sorted(seen):         
            for point in seen[distance]:
                result.append(point)
                if len(result) == k:        
                    return result

        return result


