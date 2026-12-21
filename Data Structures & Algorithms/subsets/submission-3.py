class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]

        old = self.subsets(nums[1:])

        new = [[nums[0]]+ s for s in old]

        return old + new
        
        

