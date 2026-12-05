class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        unordered_set<int> hashMap; 

        for(int num : nums){
            if(hashMap.contains(num)){
                return true;
            } else {
                hashMap.insert(num);
            }
        }
        return false;
    }
};