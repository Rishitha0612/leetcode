class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        x=set()
        l=0
        ml=0
        for i in range(len(s)):
            while s[i] in x:
                x.remove(s[l])
                l+=1
            x.add(s[i])
            ml=max(ml,i-l+1)
        return ml 
