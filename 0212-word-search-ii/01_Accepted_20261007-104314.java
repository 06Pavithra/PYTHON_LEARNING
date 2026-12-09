import java.util.*;

class Solution {

    class TrieNode {
        TrieNode[] children = new TrieNode[26];
        String word;
    }

    private TrieNode root = new TrieNode();
    private List<String> result = new ArrayList<>();
    private int rows;
    private int cols;

    public List<String> findWords(char[][] board, String[] words) {

        // Build Trie
        for (String word : words) {
            insert(word);
        }

        rows = board.length;
        cols = board[0].length;

        // Start DFS from every cell
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                dfs(board, r, c, root);
            }
        }

        return result;
    }

    private void insert(String word) {
        TrieNode node = root;

        for (char ch : word.toCharArray()) {
            int index = ch - 'a';

            if (node.children[index] == null) {
                node.children[index] = new TrieNode();
            }

            node = node.children[index];
        }

        // Store the complete word
        node.word = word;
    }

    private void dfs(char[][] board, int r, int c, TrieNode node) {

        char ch = board[r][c];

        // Current character doesn't exist in Trie
        if (ch == '#') {
            return;
        }

        TrieNode next = node.children[ch - 'a'];

        if (next == null) {
            return;
        }

        // Found a complete word
        if (next.word != null) {
            result.add(next.word);

            // Prevent duplicates
            next.word = null;
        }

        // Mark current cell as visited
        board[r][c] = '#';

        // Up
        if (r > 0) {
            dfs(board, r - 1, c, next);
        }

        // Down
        if (r < rows - 1) {
            dfs(board, r + 1, c, next);
        }

        // Left
        if (c > 0) {
            dfs(board, r, c - 1, next);
        }

        // Right
        if (c < cols - 1) {
            dfs(board, r, c + 1, next);
        }

        // Restore cell
        board[r][c] = ch;
    }
}
