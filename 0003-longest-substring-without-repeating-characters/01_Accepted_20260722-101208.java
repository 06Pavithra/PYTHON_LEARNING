class Solution {
    public int lengthOfLongestSubstring(String s) {
        HashMap<Character, Integer> charIndex = new HashMap<>();

        int left = 0;
        int maxLength = 0;

        for (int right = 0; right < s.length(); right++) {

            char current = s.charAt(right);

            // If character is already in the current window,
            // move left pointer
            if (charIndex.containsKey(current) && charIndex.get(current) >= left) {
                left = charIndex.get(current) + 1;
            }

            // Store/update the latest index of the character
            charIndex.put(current, right);

            // Calculate current window length
            maxLength = Math.max(maxLength, right - left + 1);
        }

        return maxLength;
    }
}
