class Solution {
public:
    int secondHighest(string s) {
        int lar = -1;
        int sec = -1;
        for(char c : s){
            if(isdigit(c)){
                int val = (c-'0');
                if(val > lar){
                    sec = lar;
                    lar = val;
                }else if(val> sec && val < lar){
                    sec = val;
                }
            }
        }
        return sec;
    }
};