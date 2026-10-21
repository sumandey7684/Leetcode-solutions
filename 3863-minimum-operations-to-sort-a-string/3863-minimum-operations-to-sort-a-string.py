class Solution(object):
    def minOperations(self, s):

        n = len(s)
        
        if all(s[i] <= s[i + 1] for i in range(n - 1)):
            return 0
        
        if n == 2:
            return -1
        
        min_char = min(s)
        max_char = max(s)
        
        if s[0] == min_char or s[-1] == max_char:
            return 1
        
        if min_char not in s[:-1] and max_char not in s[1:]:
            return 3
        
        return 2