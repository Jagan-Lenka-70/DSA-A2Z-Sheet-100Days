class Solution {
public:
    string predictPartyVictory(string senate) {
        int n = senate.size();
        queue<int> r, d;

        // store the turn order (index) of each senator
        for(int i = 0; i < n; i++)
            if(senate[i] == 'R')
                r.push(i);
            else
                d.push(i);

        // the one who acts first bans the other and returns next round
        while(!r.empty() && !d.empty()) {
            if(r.front() < d.front())
                r.push(r.front() + n);
            else
                d.push(d.front() + n);

            r.pop(), d.pop();
        }

        return r.empty() ? "Dire" : "Radiant";
    }
};