class Solution(object):
    def checkString(self, s):
        seen_b = False
        for ch in s:
            if ch == 'b':
                seen_b = True
            elif seen_b:  # ch == 'a' after a 'b'
                return False
        return True