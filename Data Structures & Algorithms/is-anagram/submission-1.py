class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_d={}
        t_d={}
        for i in s:
            s_d[i]=s_d.get(i,0)+1
        for j in t:
            t_d[j]=t_d.get(j,0)+1
        if len(s)!=len(t):
            return False
        for w in s:
            if s_d.get(w,0) != t_d.get(w,0):
                return False
        else:
            return True 
    