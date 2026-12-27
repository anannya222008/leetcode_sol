class Solution(object):
    def firstPalindrome(self, words):
        """
        :type words: List[str]
        :rtype: str
        """
        for word in words:
            left, right = 0, len(word) - 1
            while left < right and word[left] == word[right]:
                left += 1
                right -= 1
            if left >= right:
                return word
        return ""