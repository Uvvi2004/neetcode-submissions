class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        track = {}

        for i in range(len(numbers)):

            if target - numbers[i] in track:
                return [track[target-numbers[i]]+1, i+1]
            
            track[numbers[i]] = i

        return
        