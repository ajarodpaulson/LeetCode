class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        start, end = 0, 0
        min_len = float(inf)
        curr_sum = 0
        while end < len(nums):
            curr_sum += nums[end]
            while curr_sum >= target:
                min_len = min(min_len, end - start + 1)
                curr_sum -= nums[start]
                start += 1
            end += 1
        return min_len if min_len != float(inf) else 0
            



        