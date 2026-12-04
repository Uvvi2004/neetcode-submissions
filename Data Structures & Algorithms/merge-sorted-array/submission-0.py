class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        nums1_copy = nums1[:m]

        nums2_copy = nums2[:n]

        i = 0
        j = 0
        k = 0

        while i < len(nums1_copy) and j < len(nums2_copy):

            if nums1_copy[i] <= nums2_copy[j]:
                nums1[k] = nums1_copy[i]
                i += 1
            else:
                nums1[k] = nums2_copy[j]
                j += 1
            k += 1
        while i < len(nums1_copy):
            nums1[k] = nums1_copy[i]
            i += 1
            k += 1

        while j < len(nums2_copy):
            nums1[k] = nums2_copy[j]
            j += 1
            k += 1
        

