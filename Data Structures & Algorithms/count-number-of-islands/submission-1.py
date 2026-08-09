class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        if not grid: 
            return 0
        
        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        islands = 0

        def bfs(r, c):
            q = deque([(r, c)]) 
            visited.add((r, c))

            while q: 
                val = q.popleft()
                r, c = val[0], val[1]
                
                directions = [[1,0],[0,1],[-1,0],[0,-1]]
                for dr, dc in directions: 
                    nr, nc = dr + r, dc + c 
                    if 0 <= nr < rows and 0 <= nc < cols and grid[r][c] == "1" and (nr, nc) not in visited and grid[nr][nc] == "1":
                        visited.add((nr, nc)) 
                        q.append((nr, nc))

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r, c) not in visited: 
                    bfs(r, c)
                    islands += 1

        return islands 
