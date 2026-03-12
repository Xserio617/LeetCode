class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Dictionary to store the value and its corresponding index
        hash_map = {}
        
        for index, num in enumerate(nums):
            # Calculate the required number to reach the target
            complement = target - num
            
            # If the complement exists in the map, we found the solution
            if complement in hash_map:
                return [hash_map[complement], index]
            
            # Otherwise, add the current number and its index to the map
            hash_map[num] = index
            
        # Return an empty list if no solution is found (though the problem usually guarantees one)
        return []