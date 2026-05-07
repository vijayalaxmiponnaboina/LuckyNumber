class Solution:
    def luckyNumbers(self, matrix: List[List[int]]) -> List[int]:
        n=len(matrix)
        res=[]
        for row in range(n):
            mini_value=min(matrix[row])
            col_index=matrix[row].index(mini_value)
            max_value=float('-inf')
            for i in range(n):
                max_value=max(max_value,matrix[i][col_index])
            if mini_value==max_value:
                res.append(mini_value)
        return res