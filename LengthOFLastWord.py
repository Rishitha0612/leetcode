class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s2=s.rstrip()
        if " " not in s2:
            return len(s2)
        s1=s2[::-1]
        c=0
        for i in s1:
            c+=1
            if i.isspace():
                break
        return c-1 
