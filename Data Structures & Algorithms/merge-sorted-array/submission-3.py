class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        lp, rp = m - 1, n - 1
        w = len(nums1) - 1

        while lp >= 0 and rp >= 0:
            if nums1[lp] >= nums2[rp]:
                nums1[w] = nums1[lp]
                lp -= 1
                w -= 1
            else:
                nums1[w] = nums2[rp]
                rp -= 1
                w -= 1

        while rp >= 0:
            nums1[w] = nums2[rp]
            rp -= 1
            w -= 1

        while lp >= 0:
            nums1[w] = nums1[lp]
            lp -= 1
            w -= 1
            