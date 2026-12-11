class Solution(object):
    def findAnagrams(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: List[int]
        """
        left = 0
        k = len(p)
        target = {}
        final_list = []
        for char in p:
            target[char] = target.get(char, 0)+1

        window = {}
        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1
            if (right - left + 1) > k:
                left_char = s[left]
                window[left_char] = window.get(left_char, 0) - 1
                if window.get(left_char, 0) == 0:
                    window.pop(left_char, None)
                left += 1
            if window == target:             
                    final_list.append(left)
        return final_list