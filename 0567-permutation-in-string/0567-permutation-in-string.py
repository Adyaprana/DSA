class Solution(object):
    def checkInclusion(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        if len(s1) > len(s2):
            return False

        left = 0
        k = len(s1)

        target = {}
        for char in s1:
            target[char] = target.get(char, 0) + 1

        window = {}

        for right in range(len(s2)):
            char = s2[right]
            window[char] = window.get(char, 0) + 1

            if (right - left + 1) > k:
                left_char = s2[left]
                window[left_char] = window.get(left_char, 0) - 1
                if window.get(left_char, 0) == 0:
                    window.pop(left_char, None)
                left += 1
            if window == target:
                return True
        return False