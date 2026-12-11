class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        front1=[0]*2 
        front2=[0]*2
          
        for ind in range(len(prices)-1,-1,-1):
            curr=[0]*2
            for buy in range(2):
                maxi=float('-inf')        
                if(buy):
                    maxi=max(maxi,-prices[ind]+front1[0])
                    maxi=max(maxi,0+front1[1])
                else:
                    
                    maxi=max(maxi,prices[ind]+front2[1])
                    maxi=max(maxi,0+front1[0])
                curr[buy]=maxi  
            front2=front1
            front1=curr    
        return front1[1]