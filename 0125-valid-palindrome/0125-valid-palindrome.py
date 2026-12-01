class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        result = ""
        for i in s.lower():
          if i.isalpha() or i.isdigit():
              result = result + i
        if result == result[::-1]:
              return True
        else:
              return False        