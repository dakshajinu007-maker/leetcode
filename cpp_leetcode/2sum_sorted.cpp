class Solution {
public:
    vector<int> twoSum(vector<int>& numbers, int target) {
        int b=0;
        int e=numbers.size() -1 ;
        while(b<e){
            if (numbers[b]+numbers[e] > target) {
                e--;
            }
            else if (numbers[b]+ numbers[e] <target){
                b++;
            }
            else{
                return {b + 1, e + 1};;
            }
        }
        return {};
    }
};