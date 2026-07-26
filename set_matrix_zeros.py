class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        r_set=set()
        c_set=set()
        row=len(matrix)
        col=len(matrix[0])
        for r in range(row):
            for c in range(col):
                if matrix[r][c]==0:
                    r_set.add(r)
                    c_set.add(c)
        for r in range(row):
            for c in range(col):
                if r in r_set or c in c_set:
                    matrix[r][c]=0