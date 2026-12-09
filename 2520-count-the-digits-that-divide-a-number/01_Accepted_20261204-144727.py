class Solution(object):
    def countDigits(self, num):
        count=0
        a = str(num)
        for i in a:
            i=int(i)
            if(num % i== 0):
                count+=1
        return count
        