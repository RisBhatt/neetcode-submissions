class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashSet = {} # val : index

        for x, i in enumerate(nums):
            j = target - i
            if j in hashSet:
                return [hashSet[j], x]
            hashSet[i] = x
        return
                