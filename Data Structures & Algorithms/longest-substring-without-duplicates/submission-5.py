class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        lastseen = {}
        longest = 0
        start = 0
        for i in range(len(s)):
            if s[i] in lastseen and lastseen[s[i]] >= start:
                start = lastseen[s[i]] + 1
            
            curr_window = i - start + 1
            longest = max(curr_window, longest)
            lastseen[s[i]] = i

        return longest