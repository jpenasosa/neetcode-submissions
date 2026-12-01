class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        size = len(board)
        cols = [[] for _ in range(size)]
        boxes = [[] for _ in range(size)]

        # Check rows, build transpose to check columns
        for i in range(size):
            seen = set()
            for j in range(size):
                n = board[i][j]
                if n == ".":
                    continue
                
                if n in seen:
                    return False
                
                k = i//3 + 3 * (j//3)
                print(f"{k=}")
                boxes[k].append(n)
                cols[j].append(n)
                seen.add(n)

        # Check columns for duplicates
        for col in cols:
            if len(col) != len(set(col)):
                return False
        
        # Check boxes for duplicates
        for box in boxes:
            if len(box) != len(set(box)):
                return False
        
        return True