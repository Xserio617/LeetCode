class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Loop through each element in the array
        for i in range(len(nums)):
            # Loop through the remaining elements after 'i'
            for j in range(i + 1, len(nums)):
                # If the two numbers add up to the target, return their indices
                if nums[i] + nums[j] == target:
                    return [i, j]
        
        # Return an empty list if no pair is found
        return []