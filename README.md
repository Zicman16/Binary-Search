# Binary-Search
Contains my solutions for some LeetCode questions in the Binary Search group of programs

Binary Search Explanations

  Binary Search

Given an array of integers nums which is sorted in ascending order, and an integer target, write a function to search target in nums. If target exists, then return its index. Otherwise, return -1.

You must write an algorithm with O(log n) runtime complexity.

	Example 1:

Input: nums = [-1,0,3,5,9,12], target = 9
Output: 4
Explanation: 9 exists in nums and its index is 4
Example 2:

	Example 2:

Input: nums = [-1,0,3,5,9,12], target = 2
Output: -1
Explanation: 2 does not exist in nums so return -1

	My Code:

class Solution:
    def search(self, nums: List[int], target: int) -> int:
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

Explanation: 

Step 1: set the pointers

We will set i and the beginning, and j at the end. We will find the index that is in the middle of these two, and check the number against the target.

If this is the target, we return that index.

Step 2: searching the array

If the initial search doesn’t work, then we need to reset either the i or j pointer. If the target value is greater than the value in the middle, we set i to the right of the middle and search again. If the target is lesser than value, then we set j to the left of the middle index, and search again. 

	This will continue until we either find the target or we run out of available searches. We’ve run out of places to search when i is greater than j. (i <=  j)




  Search a 2D Matrix

You are given a m x n integer matrix with the following two properties:

Each row is sorted in non-decreasing (ascending) order.
The first integer of each row is greater than the last integer of the previous row

Given an integer target, return true if the target is in the matrix

Example 1:
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
Output: true


Example 2:
Input: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
Output: false


	My Code:

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        
        # we will check to see which row the target is in. This is achieved by taking a row, and seeing if the target is between the first and last value of that row.abs
        for i in matrix:
            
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

Explanation:

Step 1: Search the rows

To begin, we need to find which row to check for the target. This is achieved by checking from left to right (Up to down). We will check to see if the target is between the first and last values of that row

	If the target is within the two values, we have found our target row.

	If the target is not within the two values, we move on to the next row.

If each row has failed, we can conclude that the target is not within the matrix.

Small note: if the target is smaller than the first element of the first row. We can just conclude that it is false.

	Step 2: Searching the target row:

Assuming we’ve found our target row, we just need to search it for the target value. We will remove this row and use binary search to locate the target.

	At this point, we are in a binary search situation, the same as the above. If the binary search finds the target, we return True. 

	If the binary search can’t find the target, we can return false.
 



  Koko Eating Bananas

Koko loves to eat bananas. There are n piles of bananas, the ith pile has piles[i] bananas. The guards have gone and will come back in h hours.

Koko can decide her bananas-per-hour eating speed of k. Each hour, she chooses some pile of bananas and eats k bananas from that pile. If the pile has less than k bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the minimum integer k such that she can eat all the bananas within h hours.


  Example 1:

Input: piles = [3,6,7,11], h = 8
Output: 4

  Example 2:

Input: piles = [30,11,23,4,20], h = 5
Output: 30


  Example 3:

Input: piles = [30,11,23,4,20], h = 6
Output: 23


  My Code:

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # Sets our initial bounds
        bottom = 1
        top = max(piles)
        fastest_speed = top

        # This will continually check until we run out of options
        while bottom <= top:

            # this finds the speed we are going to check
            curr_speed = (top + bottom) // 2

            # finds the total time to each all bananas
            total_time = self.findTotalTime(piles, curr_speed)

            # we have found valid time. 
            if total_time <= h:

                # update the fastest speed in necessary
                fastest_speed = min(fastest_speed, curr_speed)

                # updates the top bound in order to find a better time
                top = curr_speed - 1

            # The speed we've found is too slow, we update the bottom bound to find a valid time
            else:
                bottom = curr_speed + 1

        return fastest_speed
                

    # This function will find and return the total time it takes to eat all of the bananas at the given speed
    def findTotalTime(self, piles: list[int], speed):
        total = 0

        for i in piles:
            total = (math.ceil(i / speed)) + total
        
        return total


Explanation:

To start, we need to set our bounds. The bottom bound will be 1. This is because koko has to atleast one banana per hour. The top bound will be the greatest value in the list. This is because we know that at this speed, she will be able to eat all of the bananas in the allotted time

	Now we can start looking for the minimum time. This will be achieved via a binary search. We take our bounds and find the speed that is in the center of these bounds. (Top + Bottom // 2)

With this speed, we will check to see if it will work. This is achieved by iterating through the array and dividing each value by our speed, then rounding up. If the total time is lower than h, we have found a valid time.

In the case that a valid time is found, we need to check to see if we can find an even faster time. The top bound will be moved below the current speed (curr_speed - 1). We will run the binary search again and check the resulting number. We will also set this speed as our new fastest speed.

In the case that we find a number that is too slow, we need to find a greater speed. This is achieved by moving the bottom bound above the current speed (curr_speed + 1). We will run the binary search again and check the resulting number.

We will be done searching when the bottom bound has become greater than the top bound. (bottom <= top)



  Find Minimum in Rotated Sorted Array

Suppose an array of length n sorted in ascending order is rotated between 1 and n times. For example, the array nums = [0,1,2,4,5,6,7] might become:

[4,5,6,7,0,1,2] if it was rotated 4 times

[0,1,2,3,4,5,6,7] if it was rotated 7 times 

Notice that rotating an array  [a[0], a[1], a[2], ..., a[n-1]] 1 time results in the array [a[n-1], a[0], a[1], a[2], ..., a[n-2]].

Given the sorted rotated array nums of unique elements, return the minimum element of this array.

You must write an algorithm that runs in O(log n) time.

Example 1:
Input: nums = [3,4,5,1,2]
Output: 1
Explanation: The original array [1,2,3,4,5] was rotated 3 times.



  Example 2:
Input: nums = [4,5,6,7,0,1,2]
Output: 0
Explanation: The original array was [0,1,2,4,5,6,7] and it was rotated 4 times.


  Example 3: 
Input: nums = [11,13,15,17]
Output: 11
Explanation: The original array was [11,13,15,17] and it was rotated 4 times.


	My Code: 

Class Solution:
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

Explanation:

In this case, the target element will be in the unsorted section of the array. We find the unsorted section by calculating the middle index. If the value at the middle index is greater than the value at the top index, the unsorted section is to the right of the middle. In this case, we update the bottom index to the left of the middle.

If the value at the middle index is lower than the value at the top, the unsorted part of the array is to the left of the middle. We update the top index to be on point to the left of the middle.

At this point, we calculate a new middle and continue our search. Once the bottom is no longer less than our top index value, the bottom index should be located on the actual minimum value. We return the value at this index.

