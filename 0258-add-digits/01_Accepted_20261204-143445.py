class Solution(object):
    def addDigits(self, num):
      
        while num>=10:
            x=0
            while num>0:
                rem = num%10
                x=x+rem
                num=num//10
                
            num = x
        return num