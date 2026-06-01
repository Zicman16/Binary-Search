class Solution:
    def findMin(self, nums: list[int]) -> int:
        # Places pointers. I at the beginning, J at the end, and K in the middle. 
        i = 0
        j = len(nums) - 1
        k = (i + j) // 2 

        # Checks to see which part of the array we're going to begin our search.

            # we need to check the left side of the array.
        if nums[i] > nums[k]:
            bottom = i
            top = k
            # current_min = min(nums[bottom], nums[top])





            # we need to check the right side of the array.
        elif nums[k] > nums[j]:
            bottom = k
            top = j
            # current_min = min(nums[bottom], nums[top])
        
            # the array is in perfect ascending order, meaning the minimum is located at the first index. 
        elif nums[i] <= nums[k] and nums[k] <= nums[j]:
            return nums[i]

        
        current_min = min(nums[bottom], nums[top])

        # while bottom <= top:
        while bottom < top:
            middle = (top + bottom) // 2

            if nums[middle] > nums[top]:
                #bottom = middle + 1
                top = middle - 1

                current_min = min(nums[middle], current_min)

            elif nums[middle] < nums[top]:
                #top = middle - 1
                bottom = middle + 1

                current_min = min(nums[middle], current_min)

        return current_min


    def findMin2(self, nums: list[int]) -> int:
        # Places pointers. I at the beginning, J at the end, and K in the middle. 
        i = 0
        j = len(nums) - 1
        k = (i + j) // 2 

        # Checks to see which part of the array we're going to begin our search.

            # we need to check the left side of the array.
        if nums[i] > nums[k]:
            bottom = i
            top = k
            # current_min = min(nums[bottom], nums[top])

            # we need to check the right side of the array.
        elif nums[k] > nums[j]:
            bottom = k
            top = j
            # current_min = min(nums[bottom], nums[top])
        
            # the array is in perfect ascending order, meaning the minimum is located at the first index. 
        elif nums[i] <= nums[k] and nums[k] <= nums[j]:
            return nums[i]

        # chooses our initial minimum value from the top and bottom indices 
        current_min = min(nums[bottom], nums[top])

        # we determine if the array is even or odd length. If odd, we continue as normal. If it is even, we need use a slightly different part of our code.abs
        if len(nums) % 2 == 1:
            # while bottom <= top:
            while bottom < top:
                middle = (top + bottom) // 2

                if nums[middle] > nums[top]:
                    # bottom = middle + 1
                    # top = middle - 1
                    top = middle

                    current_min = min(nums[middle], current_min)

                elif nums[middle] < nums[top]:
                    #top = middle - 1
                    bottom = middle + 1

                    current_min = min(nums[middle], current_min)

            return current_min
        
        # and even number length array was detected.
        else:

            while bottom < top:
                middle = (top + bottom) // 2

                if nums[middle] > nums[top]:
                    bottom = middle + 1

                    current_min = min(nums[middle], current_min)

                elif nums[middle] < nums[top]:
                    #top = middle - 1
                    top = middle

                    current_min = min(nums[middle], current_min)

            return current_min

    def findMin3(self,  nums: list[int]) -> int:
        start = 0
        end = len(nums) - 1

        while start < end:

            # mid = start + (end - start) // 2
            mid = (end + start) // 2

            if nums[mid] > nums[end]:
                start = mid + 1

            else:
                end = mid
        return nums[start]


    def findMin4(self,  nums: list[int]) -> int:
        # Sets the initial indices
        bottom = 0
        top = len(nums) - 1

        while bottom < top:
            
            middle = (top + bottom) // 2

            if nums[middle] > nums[top]:
                bottom = middle + 1

            else:
                top = middle
        return nums[bottom]


Sol = Solution()

# Test Cases
nums = [3,4,5,1,2]
# nums = [4,5,6,7,0,1,2]
# nums = [11,13,15,17]
# nums = [1]
# nums = [3,4,5,6,1,2] # I may need to fix my solution for an even number length nums array.
# nums = [7,8,1,2,3,4,5,6]
# nums = [3,4,5,6,7,1,2]

res = Sol.findMin4(nums)

print(res)