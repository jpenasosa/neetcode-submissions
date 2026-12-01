class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        size = len(board)
        cols = [set() for _ in range(size)]
        boxes = [set() for _ in range(size)]

        # Check rows, build transpose to check columns
        for i in range(size):
            row = set()
            for j in range(size):
                n = board[i][j]
                if n == ".":
                    continue
                
                k = i//3 + 3 * (j//3)
                # Exit if duplicate in current row, col or box
                if (
                    n in row
                    or n in cols[j]
                    or n in boxes[k]
                ):
                    return False

                # Update sets
                row.add(n)
                cols[j].add(n)
                boxes[k].add(n)
        
        return True
