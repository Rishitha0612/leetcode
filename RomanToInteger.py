class Solution:
    def romanToInt(self, s: str) -> int:
        ans=0
        values={'L':50,'C':100,'D':500,'M':1000,'X':10,'V':5,'I':1}
        i=0
        while i<len(s):
            if i<(len(s)-1) and values[s[i]]<values[s[i+1]] :
                ans=ans+(values[s[i+1]]-values[s[i]])
                i=i+1
            else:
                ans=ans+values[s[i]]
            i=i+1    
        return ans
