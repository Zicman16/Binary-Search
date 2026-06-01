import math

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




Sol = Solution()

# test cases
piles = [3,6,7,11]
h = 8

# piles = [30,11,23,4,20]
# h = 5

# piles = [30,11,23,4,20]
# h = 6

res = Sol.minEatingSpeed(piles, h)

print(res)


# Practice for calculating the total speed

# speed = 6
# piles2 = [3,6,7,11]
# total = 0

# for i in piles2:
#     total =  (math.ceil(i / speed)) + total

# print(f"the total time: {total}")

