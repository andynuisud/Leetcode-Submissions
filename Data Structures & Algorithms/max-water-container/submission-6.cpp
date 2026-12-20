class Solution {
public:
    int maxArea(vector<int>& heights) {
        int left = 0; 
        int right = heights.size()-1; 

        int maxWater = 0; 

        while(left < right){
            int minHeight = min(heights[left], heights[right]);
            int distance = right - left;

            maxWater = max((distance * minHeight), maxWater);

            if(heights[left] >= heights[right]){
                right--; 
            } else {
                left++; 
            }
        }

        return maxWater;
    }
};
