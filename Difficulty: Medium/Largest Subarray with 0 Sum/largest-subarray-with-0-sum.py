class Solution:
    def maxLength(self, arr):
        # code here
        max_len = 0
        curr_sum = 0
        first_seen = {0 : -1}               # stores {sum : starting index}
        for i, num in enumerate(arr):
            curr_sum += num
            if curr_sum in first_seen:
                curr_len = i - first_seen[curr_sum]
                max_len = max(curr_len, max_len)
            
            if curr_sum not in first_seen:
                first_seen[curr_sum] = i
        return max_len