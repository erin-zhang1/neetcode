class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            L, R = 0, len(row) - 1
            if target > row[R]:
                continue
            elif target < row[L]:
                return False
            else:
                while L <= R:
                    mid = (L + R)//2
                    if target > row[mid]:
                        L = mid + 1
                    elif target < row[mid]:
                        R = mid - 1
                    else: 
                        return True
            return False
        return False

