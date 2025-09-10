from typing import List, int

class Solution:
    def twoSum(self, nums, target):
        map = {}
        for idx in range(len(nums)):
            first = nums[idx]
            second = target - first
            if second in map:
                return [map.get(second), idx]
            else:
                map[first] = idx
        return []

    

# nums=[-1,-2,-3,-4,-5]
# target=-8
nums=[3,4,5,6]
target=7
print(Solution().twoSum(nums, target))