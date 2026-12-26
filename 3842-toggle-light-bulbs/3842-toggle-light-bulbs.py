class Solution(object):
    def toggleLightBulbs(self, bulbs):
        state = [False] * 101
        for b in bulbs:
            state[b] = not state[b]
        return [i for i in range(1, 101) if state[i]]