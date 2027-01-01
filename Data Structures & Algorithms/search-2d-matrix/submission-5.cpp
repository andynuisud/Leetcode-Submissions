class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int targetIndex = 0; 

        for(int i = 0; i < matrix.size(); i++){
            int left = matrix[i][0]; 
            int right = matrix[i][matrix[i].size()-1];

            if((left <= target) && (target <= right)){
                targetIndex = i; 
            }
        }

        int left = 0; 
        int right = matrix[targetIndex].size()-1; 

        while(left <= right){
            int mid = left + (right - left) / 2; 

            if(matrix[targetIndex][mid] > target){
                right = mid - 1; 
            } else if (matrix[targetIndex][mid] < target){
                left = mid + 1; 
            } else{
                return true;
            }
        }

        return false;
    }
};