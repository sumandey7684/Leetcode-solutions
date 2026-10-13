class Solution(object):
    def carFleet(self, target, position, speed):
        fleets = cur = 0
        for p, s in sorted(zip(position, speed), reverse=True):
            time = float(target - p) / s
            if time > cur:
                fleets, cur = fleets + 1, time
        return fleets