class Solution:
    def search(self, nums: list[int], target: int) -> int:
        
        i = 0
        j = len(nums) - 1

        while i <= j:

            mid = (j + i) // 2

            if nums[mid] == target:
                return mid

            elif nums[mid] < target:
                i = mid + 1

            else:
                j = mid - 1

        return -1



Sol = Solution()

# test cases
# nums = [-1,0,3,5,9,12]
# target = 9

# nums = [2,5]
# target = 5

# nums = [5]
# target = 5

nums = [1,3,5]
target = 5


res = Sol.search(nums, target)

print(res)