class Solution(object):
    def addStrings(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        n1 = len(num1)
        n2 = len(num2)
        carry = 0
        result = ""
        
        while n1 > 0 or n2 > 0 or carry > 0:
        
            if n1 > 0:
                digit1 = int(num1[n1-1])
            else:
                digit1 = 0
            if n2 > 0:
                digit2 = int(num2[n2-1])
            else:
                digit2 = 0
            total = digit1 + digit2 + carry
            digit = total % 10
            carry = total // 10
            result = str(digit) + result
            n1 -= 1
            n2 -= 1
        return result