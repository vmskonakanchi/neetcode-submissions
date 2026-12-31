class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_dict = {}

        for i in range(len(nums)):
            nums_dict[nums[i]] = nums_dict.get(nums[i],0) + 1

        buckets = [[] for i in range(len(nums) + 1)]

        for num,count in nums_dict.items():
            buckets[count].append(num)
        
        result = []

        for i in range(len(buckets) - 1, 0 , -1):
            for j in buckets[i]:
                result.append(j)
                if len(result) == k:
                    return result