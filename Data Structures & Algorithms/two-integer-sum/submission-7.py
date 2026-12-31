class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        num_dict = {}

        for i in range(n):
            diff = target - nums[i]
            if nums[i] in num_dict:
                return [num_dict[nums[i]], i]
            num_dict[diff] = i

        return []