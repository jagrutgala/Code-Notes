class Solution:
    """
    Took too long
    """
    def is_palindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        while i < j:
            if s[i] != s[j]: return False
            i+=1
            j-=1
        return True

    def longestPalindrome(self, s: str) -> str:
        i = 0
        window = 2
        max_palindrome = 1
        max_palindrome_sub = s[0]

        for w in range(window, len(s)+1):
            for i, v in enumerate(s):
                sub_str = s[i:i + w]
                sub_str_len = len(sub_str)
                # print(sub_str)
                if self.is_palindrome(sub_str) and sub_str_len >= max_palindrome:
                    max_palindrome = sub_str_len
                    max_palindrome_sub = sub_str
                    break

        return max_palindrome_sub
