class Solution(object):
    def canMakeSubsequence(self, s, t):
        m, n = len(s), len(t)
        if m > n:
            return False

        pref = []
        j = -1
        for ch in s:
            j = t.find(ch, j + 1)
            if j == -1:
                break
            pref.append(j)

        if len(pref) == m:
            return True

        r = n
        for i in range(m - 1, -1, -1):
            if i <= len(pref):
                l = pref[i - 1] if i > 0 else -1
                if l + 1 < r:
                    return True
            r = t.rfind(s[i], 0, r)
            if r == -1:
                break

        return False