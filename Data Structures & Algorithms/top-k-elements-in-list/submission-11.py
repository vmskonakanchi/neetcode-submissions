class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_dict = {}

        for num in nums:
            nums_dict[num] = nums_dict.get(num,0) + 1

        buckets = [[] for i in range(len(nums) + 1)]

        for num,count in nums_dict.items():
            buckets[count].append(num)
        
        result = []

        for i in range(len(buckets) - 1, 0 , -1):
            for j in buckets[i]:
                result.append(j)
                if len(result) == k:
                    return result