class NumArray {

    private int[] nums;
    private int[] tree;
    private int n;

    public NumArray(int[] nums) {
        this.n = nums.length;
        this.nums = nums.clone();
        this.tree = new int[n + 1];

        // Build Fenwick Tree
        for (int i = 0; i < n; i++) {
            add(i + 1, nums[i]);
        }
    }

    // Add value to Fenwick Tree
    private void add(int index, int value) {
        while (index <= n) {
            tree[index] += value;
            index += index & -index;
        }
    }

    // Prefix sum from index 1 to index
    private int prefixSum(int index) {
        int sum = 0;

        while (index > 0) {
            sum += tree[index];
            index -= index & -index;
        }

        return sum;
    }

    public void update(int index, int val) {
        int difference = val - nums[index];

        nums[index] = val;

        // Fenwick Tree uses 1-based indexing
        add(index + 1, difference);
    }

    public int sumRange(int left, int right) {
        // Prefix sum up to right
        int rightSum = prefixSum(right + 1);

        // Prefix sum before left
        int leftSum = prefixSum(left);

        return rightSum - leftSum;
    }
}
