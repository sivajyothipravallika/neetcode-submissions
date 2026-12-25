class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Create 9x9 grids of False for rows, columns, and boxes
        rows = [[False] * 9 for _ in range(9)]
        cols = [[False] * 9 for _ in range(9)]
        boxes = [[False] * 9 for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    continue

                # Convert character '1'-'9' to array index 0-8
                num_idx = int(val) - 1
                # Flatten (r // 3, c // 3) into a single box index 0-8
                box_idx = (r // 3) * 3 + (c // 3)

                if rows[r][num_idx] or cols[c][num_idx] or boxes[box_idx][num_idx]:
                    return False

                rows[r][num_idx] = True
                cols[c][num_idx] = True
                boxes[box_idx][num_idx] = True

        return True
    