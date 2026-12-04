# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:

        if len(pairs) <= 1:
            return pairs

        left_pair = pairs[:len(pairs)//2]
        right_pair = pairs[len(pairs)//2:]

        self.mergeSort(left_pair)
        self.mergeSort(right_pair)

        i = 0
        j = 0
        k = 0

        while i < len(left_pair) and j < len(right_pair):

            if left_pair[i].key <= right_pair[j].key:

                pairs[k] = left_pair[i]
                i += 1
            else:
                pairs[k] = right_pair[j]
                j += 1
            
            k += 1
        
        while i < len(left_pair):
            pairs[k] = left_pair[i]
            i += 1
            k += 1

        while j < len(right_pair):
            pairs[k] = right_pair[j]
            j += 1
            k += 1
        
        return pairs

