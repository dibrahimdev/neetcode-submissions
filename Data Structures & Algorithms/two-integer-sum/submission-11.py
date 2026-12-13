class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        counts = {}
        result = []
        for index, num in enumerate(nums):
            counts[num] = index
        for i in range(len(nums)):
            comp = target - nums[i]
            if comp in counts and counts[comp] != i:
                return [i, counts[comp]]

        
            
            
            