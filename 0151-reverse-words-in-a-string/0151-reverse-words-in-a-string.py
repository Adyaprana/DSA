class Solution(object):
    def reverseWords(self, s):
        words = s.split()
        reversed_word = words[::-1]
        return ' '.join(reversed_word)
        