class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictS={}
        dictT={}
        for ch in s:
            dictS[ch]=dictS.get(ch,0)+1
        for ch in t:
            dictT[ch]=dictT.get(ch,0)+1  
        return dictS==dictT

        