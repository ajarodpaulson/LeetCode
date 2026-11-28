class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start, end = 0, 0
        chars_seen = set()
        longest = 0
        while end < len(s):
            c = s[end]
            while c in chars_seen:
                chars_seen.remove(s[start])
                start += 1
            chars_seen.add(c)
            longest = max(longest, end - start + 1)
            end += 1
        return longest
# time: O(n)... because essentially increase the size of the window one element at a time and although we may need to shrink it, once an element has been removed from the window it cannot get reintroduced
# space: O(n)
            
            

        