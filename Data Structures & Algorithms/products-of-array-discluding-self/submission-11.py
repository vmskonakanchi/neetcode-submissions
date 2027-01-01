class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left = 1
        left_arr = [0] * n

        for i in range(n):
            left_arr[i] = left
            left *= nums[i]

        right = 1
        right_arr = [0] * n

        for i in range(n - 1, -1, -1):
            left_arr[i] *= right
            right *= nums[i]

        return left_arr