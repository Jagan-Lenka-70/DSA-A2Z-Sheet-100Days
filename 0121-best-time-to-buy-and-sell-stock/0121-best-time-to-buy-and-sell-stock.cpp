class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int profit = 0;
        int cur = INT_MAX;
        for(int i = 0;i < prices.size();i++){
            if(cur > prices[i]){
                cur = prices[i];
            }else{
                profit = max(profit, prices[i]- cur);
            }
        }
        return profit;
    }
};