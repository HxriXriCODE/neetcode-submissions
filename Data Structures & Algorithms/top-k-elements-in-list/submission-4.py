class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        holder={}
        
        for i in nums:
            holder[i]=holder.get(i,0)+1
        
        holder2=sorted(holder.items() , key=lambda x:x[1] , reverse=True)
        #holder2 is set and stores in ((2,3),(3,3),(1,1)) key,value so, 00 -> 2 
        l=[]
        for i in range(k):
            l.append(holder2[i][0])
        return l 
            
