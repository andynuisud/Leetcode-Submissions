class Solution {
public:
    bool isPalindrome(string s) {
        
        int left = 0; 
        int right = s.length()-1; 

        while (left < right){
            unsigned char leftVal = s[left];
            unsigned char rightVal = s[right];
        
            if(!std::isalnum(leftVal)){
                left++; 
                continue;
            } 
            if(!std::isalnum(rightVal)){
                right--; 
                continue; 
            }

            if(std::tolower(leftVal) != std::tolower(rightVal)){
                return false; 
            }
            left++; 
            right--; 
        }

        return true; 
    }
};
