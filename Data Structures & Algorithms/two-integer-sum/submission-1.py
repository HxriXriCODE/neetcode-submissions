class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        holder={}
        for i in range(len(nums)):
            s=target-nums[i]
            if s in holder:
                return [holder[s],i]
            
            else :
                holder[nums[i]]=i

        