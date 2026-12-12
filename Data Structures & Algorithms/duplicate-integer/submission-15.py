class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counts = {}
        for key, value in enumerate(nums):
            counts[key] = value
        nums = []
        for val in counts.values():
            if(val in nums):
                return True
            else:
                nums.append(val)
        return False
