class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int count = 1;
        sort(nums.begin(), nums.end());
        int n = nums.size();

        for (int i = 1; i < n; i++) {
            if (nums[i] == nums[i - 1]) {
                count++;
            } else {
                if (count > n / 2) {
                    return nums[i - 1];
                }
                count = 1;
            }
        }

        if (count > n / 2) {
            return nums[n - 1];
        }

        return -1;
    }
};