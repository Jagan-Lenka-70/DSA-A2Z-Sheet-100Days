class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int maxC = 0;
        int cnt= 0;
        for(int i = 0;i < nums.size();i++){
            if(nums[i] == 1){
                cnt++;
                maxC= max(maxC, cnt);
            }else{
                cnt = 0;;
            }
        }
        return maxC;
    }
};