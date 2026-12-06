class Solution:
    def subarrayXor(self, arr, m):
        # code here
        count = 0
        freq = {0 : 1}              # stores {xor : frequency}
        curr_xor = 0
        for num in arr:
            curr_xor = curr_xor^num
            required = curr_xor^m
            if required in freq:
                count += freq[required]
            freq[curr_xor] = freq.get(curr_xor, 0) + 1
        return count