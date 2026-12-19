class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        altitude = 0
        highest = 0
        for i in range(len(gain)):
            altitude = altitude + gain[i]
            if altitude > highest:
                highest = altitude
        return highest

