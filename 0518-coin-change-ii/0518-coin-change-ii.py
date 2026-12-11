class Solution:
    def f(self,ind,target,coins):
        if(target==0):
            return 1
        if(ind==0):
            if(target%coins[0]==0):
                return 1
            return 0                
        not_take=0+self.f(ind-1,target,coins)
        take=0
        if(target>=coins[ind]):
            take=self.f(ind,target-coins[ind],coins)
        return take+not_take

    def change(self, amount: int, coins: list[int]) -> int:
        n=len(coins)
        prev=[0]*(amount+1)
        for ind in range(n):
            prev[0]=1
        for target in range(amount+1):
            if(target%coins[0]==0):
                prev[target]=1
            else:
                prev[target]=0
        for ind in range(1,n):
            curr=[0]*(amount+1)
            curr[0]=1
            for target in range(1,amount+1):
                not_take=0+prev[target]
                take=0
                if(target>=coins[ind]):
                    take=curr[target-coins[ind]]
                curr[target]=take+not_take
            prev=curr
        
            
        
        return prev[amount]

        