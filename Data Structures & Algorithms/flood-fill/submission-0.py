class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        original = image[sr][sc]

        visited = set()
        
        def dfs(row, col):
            if row < 0 or col < 0:
                return
            if row >= len(image) or col >= len(image[0]):
                return

            if (row,col) in visited:
                return

            if image[row][col] != original:
                return
            
            if image[row][col] != color and image[row][col] == original:
                image[row][col] = color
            
            visited.add((row,col))
            
            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)

        dfs(sr, sc)
        return image
            
            

