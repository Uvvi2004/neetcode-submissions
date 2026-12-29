class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        cache = [[0] * n for i in range(m)]

        def help(r,c,cache):
            if r >= m or c >= n:
                return 0

            if cache[r][c] > 0:
                return cache[r][c]
            
            if r == m-1 and c == n - 1:
                return 1
            
            cache[r][c] = (help(r+1,c,cache)+help(r,c+1,cache))

            return cache[r][c]

        return help(0,0,cache)