class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        visited = set()

        count = 0

        queue = deque()



        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    queue.append((i,j))
                    visited.add((i,j))
        
        while queue:
            for _ in range(len(queue)):
                r,c = queue.popleft()
                
                neighbours = [(1,0),(-1,0),(0,1),(0,-1)]

                for dr,dc in neighbours:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid[0]) or (nr,nc) in visited or grid[nr][nc] == 0 :
                        continue
                    
                    if grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr,nc))
                    visited.add((nr,nc))
                    
            if queue:
                count += 1

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    return -1

        return count
                    





