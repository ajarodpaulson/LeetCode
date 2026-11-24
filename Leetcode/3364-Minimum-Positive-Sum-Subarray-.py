class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        result = None
        # check each window size one at a time
        for k in range(l, r + 1):
            start, end = 0, 0
            window_sum = 0   
            while end < len(nums):  
                window_sum += nums[end] 
                if end - start + 1 > k:
                    window_sum -= nums[start]
                    start += 1
                
                if (end - start + 1) == k and window_sum > 0:
                    result = min(result, window_sum) if result is not None else window_sum
                end += 1
        
        return result if result is not None else -1