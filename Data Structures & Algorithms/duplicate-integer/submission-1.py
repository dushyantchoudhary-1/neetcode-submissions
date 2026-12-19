class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        n = len(nums)
        d = {}
        for i in nums:
            if i not in d:
                d[i] = 1
            else:
                d[i] += 1
        a = True
        for values in d.values():
            if values != 1:
                return True
        return False
            