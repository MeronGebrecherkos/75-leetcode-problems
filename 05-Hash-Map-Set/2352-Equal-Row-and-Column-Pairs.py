class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        count = 0

        for i in range(len(grid)):
            for j in range(len(grid)):

                if grid[i] == [grid[k][j] for k in range(len(grid))]:
                    count += 1

        return count
        
