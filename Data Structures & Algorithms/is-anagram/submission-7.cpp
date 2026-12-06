class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.length() != t.length()){
            return false;
        }

        unordered_map<char, int> sHash; 
        unordered_map<char, int> tHash; 

        for(int i = 0; i < s.length(); i++){
            sHash[s[i]] += 1;
            tHash[t[i]] += 1; 
        }

        return sHash == tHash;
    }
};
