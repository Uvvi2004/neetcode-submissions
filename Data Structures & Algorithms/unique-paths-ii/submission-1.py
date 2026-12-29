class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:

        row = [0] * len(obstacleGrid[0])

        row[0] = 1

        for i in obstacleGrid:
            for j in range(len(obstacleGrid[0])):

                if i[j] == 1:
                    row[j] = 0

                elif j > 0:
                    row[j] += row[j-1]

        return row[-1]   

