class Solution {
public:
    vector<int> rearrangeBarcodes(vector<int>& nums) {
        unordered_map<int,int> mp;
        for(int i=0 ; i<nums.size() ; i++) mp[nums[i]]++;

        priority_queue<pair<int,int>> pq;
        for(auto p : mp) pq.push({p.second,p.first});

        vector<int> ans;

        while(pq.size() >= 2){
            auto p1 = pq.top();
            pq.pop();
            ans.push_back(p1.second);

            auto p2 = pq.top();
            pq.pop();
            ans.push_back(p2.second);

            if(p1.first - 1 > 0) pq.push({p1.first-1,p1.second});
            if(p2.first - 1 > 0) pq.push({p2.first-1,p2.second});
        }

        if(!pq.size()) return ans;

        if(pq.size() && pq.top().first == 1){
            ans.push_back(pq.top().second);
            return ans;
        }

        return {};
    }
};