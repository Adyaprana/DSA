class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1 or numRows >= len(s):
            return s
        rows = [[] for i in range(numRows)]
        current_row = 0
        direction = 1

        for char in s:
            rows[current_row].append(char)

            if current_row == 0:
                direction = 1
            elif current_row == numRows - 1:
                direction = -1
            current_row = current_row + direction
        combined = ["".join(row) for row in rows]
        combined = "".join(combined)
        return combined
        