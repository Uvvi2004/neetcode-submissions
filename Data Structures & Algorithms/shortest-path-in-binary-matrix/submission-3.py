class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:

        if grid[0][0] == 1:
            return -1

        visited = set()
        level = 1

        queue = deque()

        queue.append((0,0))

        
        while queue:
            for _ in range(len(queue)):
                r,c = queue.popleft()
                if r == len(grid) - 1 and c == len(grid[0]) - 1:
                    return level
                neighbours = [(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(-1,1),(1,-1)]

                for dr,dc in neighbours:
                    nr,nc = dr + r, dc + c

                    if nr < 0 or nc < 0 or nr >= len(grid) or nc >= len(grid[0]) or (nr,nc) in visited or grid[nr][nc] == 1:
                        continue

                    visited.add((nr,nc)) 
                    queue.append((nr,nc))
            level += 1
        return -1

