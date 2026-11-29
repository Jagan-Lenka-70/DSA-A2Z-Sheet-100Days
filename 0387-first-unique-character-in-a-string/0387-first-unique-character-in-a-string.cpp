class Solution {
public:
    int firstUniqChar(string s) {
        int cnt[26] = {0};

        for (char c : s)                 // pass 1: count frequencies
            cnt[c - 'a']++;

        for (int i = 0; i < s.size(); i++)   // pass 2: first char with count 1
            if (cnt[s[i] - 'a'] == 1)
                return i;

        return -1;
    }
};