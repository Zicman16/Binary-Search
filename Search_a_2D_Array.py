class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        
        # we will check to see which row the target is in. This is achieved by taking a row, and seeing if the target is between the first and last value of that row.abs
        for i in matrix:
            # print(f"The row {i}")
            # print(f"The first element of the row: {i[0]}")
            # print(f"the last element of the row: {i[-1]}")
            # print("****************************************")

            # This will check to see if the can be within the current row. if so, we will perform a binary search on the row to find the 
            if target >= i[0] and target <= i[-1]:
                return self.search(i, target)
                
        

        # if we've reached here, then we have checked all available rows. we can conclude that the target is not within the array.
        return False

    def search(self, nums: list[int], target: int) -> int:
        
        i = 0
        j = len(nums) - 1

        while i <= j:

            mid = (j + i) // 2

            if nums[mid] == target:
                return True

            elif nums[mid] < target:
                i = mid + 1

            else:
                j = mid - 1

        return False

Sol = Solution()

matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
target = 13

res = Sol.searchMatrix(matrix, target)

print(res)