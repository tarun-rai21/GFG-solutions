class Solution:
    def longestSubarray(self, arr, k):  
        first_seen = {0 : -1}
        curr_sum = 0
        max_len = 0
        for i, num in enumerate(arr):
            curr_sum += num
            required = curr_sum - k    
            if required in first_seen:
                len = i - first_seen[required]
                max_len = max(max_len, len)

            if curr_sum not in first_seen:
                first_seen[curr_sum] = i
        return max_len