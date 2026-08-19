class Solution {
public:
    int trap(vector<int>& height) {
	    int lp=0;
	    int rp=height.size()-1;
	    int lmax=0;
	    int rmax=0;
	    int a=0;
	    while(lp < rp){
	        if(height[lp] < height[rp]){
	            if (height[lp]>=lmax){
	                lmax=height[lp];
	            }
	            a+=lmax-height[lp];
	            lp++;
	            } else {
	        
	                if (height[rp]>=rmax){
	                    rmax=height[rp];
	                }
	                a+=rmax-height[rp];
	                rp--;
	            }
	    
	        }
	        return a;
}
};