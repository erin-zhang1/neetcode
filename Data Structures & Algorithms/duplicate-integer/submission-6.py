class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # set, unique values
        unique_nums = set(nums) # O(n)

        if len(unique_nums) != len(nums):
            return True
        return False
            