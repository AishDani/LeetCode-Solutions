class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        mapSet = set()
        for item in nums:
            if item in mapSet:
                return True
            else:
                mapSet.add(item)
        return False