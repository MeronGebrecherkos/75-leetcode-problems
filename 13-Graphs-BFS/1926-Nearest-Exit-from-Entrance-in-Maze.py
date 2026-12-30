from collections import deque

class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:

        rows = len(maze)
        cols = len(maze[0])

        queue = deque([(entrance[0], entrance[1], 0)])

        maze[entrance[0]][entrance[1]] = "+"

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while queue:

            row, col, steps = queue.popleft()

            for dr, dc in directions:

                newRow = row + dr
                newCol = col + dc

                if 0 <= newRow < rows and 0 <= newCol < cols:

                    if maze[newRow][newCol] == ".":

                        if newRow == 0 or newRow == rows - 1 or newCol == 0 or newCol == cols - 1:
                            return steps + 1

                        maze[newRow][newCol] = "+"

                        queue.append((newRow, newCol, steps + 1))

        return -1 
