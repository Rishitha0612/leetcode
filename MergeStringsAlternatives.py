class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        n=min(len(word1),len(word2))
        str=""
        for i in range(n):
            str=str+word1[i]
            str=str+word2[i]
        if len(word1)>len(word2):    
            for i in range(n,len(word1)):
                str=str+word1[i]
        else:
            for i in range(n,len(word2)):
                str=str+word2[i]
        return str
