class Solution:
    """
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        freq_map = {}
        for ch in s:
            freq_map[ch] = freq_map.get(ch, 0) + 1

        for ch in t:
            if ch not in freq_map:
                return False
            freq_map[ch] = freq_map.get(ch, 0) - 1
            if freq_map[ch] == 0:
                del freq_map[ch]

        return len(freq_map) == 0
