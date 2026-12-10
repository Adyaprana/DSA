class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        left = 0
        freq = {}
        max_freq = 0
        max_length = 0
        for right, char in enumerate(s):
            freq[char] = freq.get(char, 0)+1
            max_freq = max(max_freq, freq[char])

            current_window = right - left + 1
            if current_window - max_freq > k:
                freq[s[left]] -= 1
                left += 1
            current_window = right - left + 1
            max_length = max(max_length, current_window)
        return max_length
