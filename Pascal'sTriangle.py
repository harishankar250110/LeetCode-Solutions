class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        triangle: list[list[int]] = []

        for row_idx in range(numRows):
            row = [1] * (row_idx + 1)
            for j in range(1, row_idx):
                row[j] = triangle[row_idx - 1][j - 1] + triangle[row_idx - 1][j]
            triangle.append(row)

        return triangle
