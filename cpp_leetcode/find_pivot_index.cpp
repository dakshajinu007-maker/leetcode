class Solution {
public:
    int pivotIndex(vector<int>& nums) {
        int lsum=0;
	    int s=0;
	    for(int i=0 ; i<nums.size() ; i++){
	        s+=nums[i];
	    }
	    for(int i=0; i< nums.size(); i++){
	        int current=nums[i];
	        if (s == (2*lsum)+current){
	            return i;
	    }
	    lsum+=current;
	    }
	    return -1;
        

    }
};