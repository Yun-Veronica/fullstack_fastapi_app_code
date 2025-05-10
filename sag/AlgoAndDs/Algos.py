# algorithms

def print_matrix(matrix):
    x = ""
    for i in matrix:
        x += " ".join(list(map(str, i)))
        x += "\n"
    return x


def convert(s: str, numRows: int) -> str:
        # Edge case: if numRows is 1, there's no zigzag pattern, return the string as is
        if numRows == 1:
            return s

        # Create a list to represent the rows
        rows = [''] * numRows
        currentRow = 0
        goingDown = False

        # Traverse through the string and assign characters to rows
        for char in s:
            rows[currentRow] += char

            # If we are at the top or bottom row, we reverse the direction
            if currentRow == 0 or currentRow == numRows - 1:
                goingDown = not goingDown

            # Move to the next row (down or up)
            currentRow += 1 if goingDown else -1

        # Join all rows to form the final result
        return ''.join(rows)





# print(convert("PAYPALISHIRING", 3))
# print(convert("PLRAASRGYSNPIIN", 4))
print(convert("PAYPALISHIRING", 4))
print("PINALSIGYAHRPI")
# print(convert("PAYPALISHIRING", 3))
# Example Usage:
print(convert("PAYPALISHIRING", 3))  # Output: "PAHNAPLSIIGYIR"
print(convert("PAYPALISHIRING", 4))  # Output: "PINALSIGYAHRPI"
print(convert("A", 1))  # Output: "A"
