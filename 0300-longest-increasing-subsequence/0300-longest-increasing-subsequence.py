class Solution:
    def f(self,ind,prev_ind,nums,dp):
        if(ind==len(nums)):
            return 0
        if(dp[ind][prev_ind+1]!=-1):
            return dp[ind][prev_ind+1]
        not_pick=self.f(ind+1,prev_ind,nums,dp)
        pick=0
        if(prev_ind==-1 or nums[ind]>nums[prev_ind]):
            pick=1+self.f(ind+1,ind,nums,dp)
        dp[ind][prev_ind+1]= max(pick,not_pick)
        return dp[ind][prev_ind+1]
    def lengthOfLIS(self, nums: list[int]) -> int:
        n=len(nums)
        front=[0]*(n+1)
        for ind in range(n-1,-1,-1):
            curr=[0]*(n+1)
            for prev_ind in range(ind-1,-2,-1):
                not_pick=front[prev_ind+1]
                pick=0
                if(prev_ind==-1 or nums[ind]>nums[prev_ind]):
                    pick=1+front[ind+1]
                curr[prev_ind+1]= max(pick,not_pick)    
            front=curr   

        return front[-1+1]
        