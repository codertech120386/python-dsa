class Solution(object):
    @staticmethod
    def zigzag_conversion(s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        result = ""
        grid = [[""] * len(s) for i in range(numRows)]
        str_len, rows, cols = len(s), len(grid), len(grid[0])
        left, top, i = 0, 0, 0
        while i < str_len:
            if top == 0:
                while top < numRows and i < str_len:
                    if top == numRows - 1:
                        grid[top][left] = s[i]
                        i += 1
                        break
                    else:
                        grid[top][left] = s[i]
                        top += 1
                        i += 1
                top -= 1
                left += 1
            else:
                grid[top][left] = s[i]
                top -= 1
                left += 1
                i += 1

        for i in range(rows):
            for j in range(cols):
                if len(grid[i][j]) > 0:
                    result += grid[i][j]
        return result


# string, numberOfRows = "PAYPALISHIRING", 3
# string, numberOfRows = "PAYPALISHIRING", 4
string, numberOfRows = "PAYPALISHIRING", 2
# string, numberOfRows = "A", 1

print(Solution.zigzag_conversion(string, numberOfRows))
