class MinStack {
    ArrayList<Integer> nums;

    public MinStack() {
        nums = new ArrayList<>();
    }
    
    public void push(int val) {
        nums.add(val);
    }
    
    public void pop() {
        if(!nums.isEmpty()){
            nums.remove(nums.size() - 1);
        }
    }
    
    public int top() {
        return nums.get(nums.size() - 1);
    }
    
    public int getMin() {
        int min = nums.get(0);
        for(int i = 1; i < nums.size(); i++){
            if(nums.get(i) < min){
                min = nums.get(i);
            }
        }
        return min;
    }
}
