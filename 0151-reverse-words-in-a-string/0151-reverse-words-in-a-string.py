# Built-in approach

class Solution(object):
    def reverseWords(self, s):
        words = s.split()
        reversed_word = words[::-1]
        return ' '.join(reversed_word)

# Manual traversal (Left to Right)
# class Solution(object):
#     def reverseWords(self, s):
#         end = len(s)
#         start = 0
#         words = []

#         while start < end:
#             while start < end and s[start] == " ":
#                 start += 1
#             if start < end:
#                 word = start
#                 while word < end and s[word] != " ":
#                     word += 1
#                 words.append(s[start:word])
#                 start = word

#         return " ".join(words[::-1])


# Manual traversal   (Right-to-left)
# class Solution(object):
#     def reverseWords(self, s):
#         end = len(s) - 1
#         words = []

#         while end >= 0:
#             while end >= 0 and s[end] == " ":
#                 end -= 1
            
#             if end < 0:
#                 break

#             start = end
#             while start >= 0 and s[start] != " ":
#                 start -= 1

#             words.append(s[start + 1 : end + 1])
#             end = start

#         return " ".join(words)
