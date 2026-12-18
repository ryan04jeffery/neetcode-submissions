class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for desired in nums:
            if desired in seen:
                return True
            seen.add(desired)
        return False