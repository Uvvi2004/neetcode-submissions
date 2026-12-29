class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:

        cache = obstacleGrid.copy()
        

        for i in range(len(cache)):
            for j in range(len(cache[0])):
                if cache[i][j] == 1:
                    cache[i][j] = -1

        def help(r,c,cache):

            if r >= len(cache) or c >= len(cache[0]):
                return 0

            if cache[r][c] == -1:
                return 0

            if cache[r][c] > 0:
                return cache[r][c]

            if r == len(cache)-1 and c == len(cache[0])-1:
                return 1

            cache[r][c] = help(r+1,c,cache) + help(r,c+1,cache)

            return cache[r][c]

        
        return help(0,0,cache)