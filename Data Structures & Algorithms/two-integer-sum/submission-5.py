class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mySet=set()
        for i in range (len(nums)):
            desired=target-nums[i]
            if desired in mySet:
                return [nums.index(desired), i]
            mySet.add(nums[i])


