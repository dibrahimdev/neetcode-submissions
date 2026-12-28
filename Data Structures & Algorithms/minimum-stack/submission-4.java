class MinStack {
    ArrayList<Integer> stack;
    ArrayList<Integer> minStack;

    public MinStack() {
        stack = new ArrayList<>();
        minStack = new ArrayList<>();
    }
    
    public void push(int val) {
        stack.add(val);
        if(minStack.isEmpty()){
            minStack.add(val);
        }else{
            int curr = Math.min(minStack.get(minStack.size() - 1), val);
            minStack.add(curr);
        }
    }
    
    public void pop() {
        if(!stack.isEmpty()){
            stack.remove(stack.size() - 1);
            minStack.remove(minStack.size() - 1);
        }
    }
    
    public int top() {
        return stack.get(stack.size() - 1);
    }
    
    public int getMin() {
        return minStack.get(minStack.size() - 1);
    }
}
