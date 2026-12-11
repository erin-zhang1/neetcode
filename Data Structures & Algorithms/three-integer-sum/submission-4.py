class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort integer array, then use two pointers approach
        result = set() # set can only stores hashable objective -> tuples, int, str. But not dict/list

        sorted_nums = sorted(nums) # O(n log n)

        for i in range(len(sorted_nums)): # O(n)
            j = i + 1  # j starts from i + 1
            k = len(sorted_nums) - 1

            while j < k:  # O(n)
                if sorted_nums[j] + sorted_nums[k] == -sorted_nums[i]:
                    result.add((sorted_nums[i], sorted_nums[j], sorted_nums[k]))
                    j += 1
                    k -= 1
                elif sorted_nums[j] + sorted_nums[k] < -sorted_nums[i]:
                    j += 1
                elif sorted_nums[j] + sorted_nums[k] > -sorted_nums[i]:
                    k -= 1

        return [list(tuples) for tuples in result]

    # Time complexity: O (n^2), Space complexity: O(n + m), n = # od integers, m = # of triplets


            