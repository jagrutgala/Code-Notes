class Solution:
    """
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    def largestAltitude(self, gain: list[int]) -> int:
        cummilative_altitude = [0]
        for i in range(0, len(gain)):
            cummilative_altitude.append(cummilative_altitude[i] + gain[i])

        max_altitude = 0
        for a in cummilative_altitude:
            if a >= max_altitude:
                max_altitude = a
        return max_altitude
