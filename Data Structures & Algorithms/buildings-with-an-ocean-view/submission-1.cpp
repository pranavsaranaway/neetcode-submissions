class Solution {
public:
    vector<int> findBuildings(vector<int>& heights) {
        vector<int> result;
        int tallestBuilding = 0;        
        for (int i = heights.size()-1;i >=0; i--){
            if (tallestBuilding < heights[i]){
                result.insert(result.begin(), i);
                tallestBuilding = heights[i];
            }
        }
        return result;
    }
};