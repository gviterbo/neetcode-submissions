class Solution {
public:
    int lastStoneWeight(vector<int>& stones) {
        priority_queue<int> pq;
        for (auto x : stones) pq.push(x);
        
        while (pq.size() > 1){
            int a, b;
            a = pq.top(); pq.pop();
            b = pq.top(); pq.pop();
            if (a == b) continue;
            pq.push(a-b);
        }
        if (pq.size() == 1) return pq.top();
        return 0;
    
    }
};
