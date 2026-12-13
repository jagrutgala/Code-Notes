class Solution:
    """
    Runtime: 4028ms | Beats: 5.00%
    Memory: 19.81MB | Beats: 62.01%
    Time Complexity: O(n^2)
    """
    def lengthOfLongestSubstring(self, string: str) -> int:
        if len(string) == len(set(string)): return len(string)

        max_substring_len = 0
        seen_characters = set()
        for i in range(len(string)):
            seen_characters.clear()
            for j, s in enumerate(string[i:]):
                if s in seen_characters: break
                seen_characters.add(s)
                if j+1 > max_substring_len:
                    max_substring_len+=1
        return max_substring_len
