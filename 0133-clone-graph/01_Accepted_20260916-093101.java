class Solution {
    public Node cloneGraph(Node node) {

        if (node == null) {
            return null;
        }

        HashMap<Node, Node> visited = new HashMap<>();

        return dfs(node, visited);
    }

    private Node dfs(Node node, HashMap<Node, Node> visited) {

        // If already cloned, return the clone
        if (visited.containsKey(node)) {
            return visited.get(node);
        }

        // Create a new node
        Node clone = new Node(node.val);

        // Store the original and cloned node
        visited.put(node, clone);

        // Clone all neighbors
        for (Node neighbor : node.neighbors) {
            clone.neighbors.add(dfs(neighbor, visited));
        }

        return clone;
    }
}