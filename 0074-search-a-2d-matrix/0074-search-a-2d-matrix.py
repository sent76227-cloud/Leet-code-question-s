class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows = len(matrix)
        colus = len(matrix[0])

        l = 0
        r = rows*colus-1
        while l<=r:
            mid = (l+r)//2
            if matrix[mid//colus][mid%colus] == target:
                return True
            elif matrix[mid//colus][mid%colus] > target:
                r = mid-1
            else:
                l = mid+1
        return False

