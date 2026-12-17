class Solution {
    public int[] twoSum(int[] nums, int target) {
        int[] result = new int[2];
        int index = 0; 
        for(int i = 0; i < nums.length; i++){
            for(int j = i + 1; j < nums.length; j++){
                if(nums[i] + nums[j] == target){
                    result[index] = i;
                    index++;
                    result[index] = j;
                }
            }
        }
        return result;
        
    }
}
