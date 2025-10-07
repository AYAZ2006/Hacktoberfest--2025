class Solution:
    def trap(self, height: List[int]) -> int:
        i,j=0,len(height)-1
        res=0
        maxleft,maxright=height[i],height[j]
        while i<j:
            if maxleft<maxright:
                i+=1
                maxleft=max(maxleft,height[i])
                res+=maxleft-height[i]
            else:
                j-=1
                maxright=max(maxright,height[j])
                res+=maxright-height[j]
        return res
        
