class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        max_len = 0
        for i in range(len(nums)):
            if (nums[i] > threshold or nums[i] % 2 != 0):
                continue
            r = i + 1
            while r < len(nums):
                if (nums[r] > threshold or nums[r-1] % 2 == nums[r] % 2):
                    max_len = max(max_len, r - i)
                    break
                r += 1
            max_len = max(max_len, r - i)
        return max_len
# time: O(n^2) since for each element i I am looking at n-i elements
# n-0 + n-1 + n-2 + ... + n-n = n^2
# space: O(1) for local variables holding primitive values     

                


        