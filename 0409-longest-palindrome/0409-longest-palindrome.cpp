class Solution {
public:
    int longestPalindrome(string s) {
        int freq[216] = {0};
        for(char ch : s){
            freq[(unsigned char)ch]++;
        }
        int len = 0;
        bool hasOld = false;
        for(int f: freq){
            if(f%2 == 0){
                len += f;
            }else{
                len += f-1;
                hasOld = true;
            }
        }
        if(hasOld){
            len += 1;
        }
        return len;
    }
};