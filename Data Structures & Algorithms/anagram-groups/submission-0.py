class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        holder={}
        for i in strs:
            s=tuple(sorted(i))
            if s in holder:
                holder[s].append(i)
            else:
                holder[s]=[i]
        return list(holder.values())
        