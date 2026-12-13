# 3. Longest Substring Without Repeating Characters

**Difficulty:** Medium

Given a string `s`, find the length of the longest substring without repeating
characters. A substring is a contiguous non-empty sequence of characters within a string.

## Example 1

**Input:** `s = "abcabcbb"`

**Output:** `3`

**Explanation:** The answer is `"abc"`, with a length of `3`. `"bca"` and `"cab"`
are also valid answers.

## Example 2

**Input:** `s = "bbbbb"`

**Output:** `1`

**Explanation:** The answer is `"b"`, with a length of `1`.

## Example 3

**Input:** `s = "pwwkew"`

**Output:** `3`

**Explanation:** The answer is `"wke"`, with a length of `3`. The answer must be
a substring; `"pwke"` is a subsequence, not a substring.

## Constraints

- `0 <= s.length <= 10^5`
- `s` consists of English letters, digits, symbols, and spaces.
