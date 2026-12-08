# class Solution(object):
#     def reverseWords(self, s):
#         words = s.split()
#         reversed_word = words[::-1]
#         return ' '.join(reversed_word)

class Solution(object):
    def reverseWords(self, s):
        end = len(s)
        start = 0
        words = []

        while start < end:
            while start < end and s[start] == " ":
                start += 1
            if start < end:
                word = start
                while word < end and s[word] != " ":
                    word += 1
                words.append(s[start:word])
                start = word

        return " ".join(words[::-1])
