class Solution(object):
    def minWindow(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: str
        """
        if s == t:
            return s

        left = 0
        right = 0

        target = {}
        for char in t:
            target[char] = target.get(char, 0) + 1

        window = {}
        required = len(target)
        formed = 0
        char = 0
        length = 0
        min_length = float('inf')
        min_start = 0
        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1
            
            if char in target:
                if window[char] == target[char]:
                    formed += 1

            while formed == required:
                length = right - left + 1

                if length < min_length:
                    min_length = length
                    min_start = left

                left_char = s[left]
                window[left_char] -= 1

                if left_char in target:
                    if window[left_char] < target[left_char]:
                        formed -= 1

                left += 1

        if min_length == float('inf'):
            return ""

        return s[min_start:min_start+min_length]