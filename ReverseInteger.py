class Solution(object):
    def reverse(self, x):
        if x<0:
            y=-x
            rev=0
            while y>0:
                dig=y%10
                rev=rev*10+dig
                y=y/10
            if rev < -2147483648 or rev > 2147483648:
                return 0
            else:        
                return -rev  
        if x>=0:  
            rev=0    
            while x>0:
                dig=x%10
                rev=rev*10+dig
                x=x/10
            if rev < -2147483648 or rev > 2147483648:
                return 0
            else:        
                return rev
