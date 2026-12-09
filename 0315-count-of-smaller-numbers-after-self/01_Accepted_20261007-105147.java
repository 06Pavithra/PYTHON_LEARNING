import java.util.*;

class Solution {

    private int[] nums;
    private int[] indexes;
    private int[] temp;
    private int[] counts;

    public List<Integer> countSmaller(int[] nums) {
        int n = nums.length;

        this.nums = nums;
        this.indexes = new int[n];
        this.temp = new int[n];
        this.counts = new int[n];

        for (int i = 0; i < n; i++) {
            indexes[i] = i;
        }

        mergeSort(0, n - 1);

        List<Integer> result = new ArrayList<>();

        for (int count : counts) {
            result.add(count);
        }

        return result;
    }

    private void mergeSort(int left, int right) {
        if (left >= right) {
            return;
        }

        int mid = left + (right - left) / 2;

        mergeSort(left, mid);
        mergeSort(mid + 1, right);

        merge(left, mid, right);
    }

    private void merge(int left, int mid, int right) {

        int i = left;
        int j = mid + 1;
        int k = left;

        // Number of elements from right half
        // that are smaller than current left element
        int smallerCount = 0;

        while (i <= mid && j <= right) {

            if (nums[indexes[j]] < nums[indexes[i]]) {

                temp[k++] = indexes[j++];
                smallerCount++;

            } else {

                counts[indexes[i]] += smallerCount;
                temp[k++] = indexes[i++];
            }
        }

        // Remaining elements from left
        while (i <= mid) {
            counts[indexes[i]] += smallerCount;
            temp[k++] = indexes[i++];
        }

        // Remaining elements from right
        while (j <= right) {
            temp[k++] = indexes[j++];
        }

        // Copy back
        for (int x = left; x <= right; x++) {
            indexes[x] = temp[x];
        }
    }
}
