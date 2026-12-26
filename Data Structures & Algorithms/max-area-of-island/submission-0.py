class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        visited = set()

        longest = 0

        
        def dfs(row,col, length):

            if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[0]):
                return length
            
            if (row,col) in visited:
                return length
            
            if grid[row][col] == 0:
                return length

            visited.add((row,col))
            length += 1


            length = dfs(row + 1, col, length)
            length = dfs(row - 1, col, length)
            length = dfs(row, col + 1, length)
            length = dfs(row, col - 1, length)
        
            return length

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1 and (row,col) not in visited:
                    longest = max(dfs(row, col, 0), longest)
        
        return longest







