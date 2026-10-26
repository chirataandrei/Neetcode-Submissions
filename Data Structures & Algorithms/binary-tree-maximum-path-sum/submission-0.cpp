/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
class Solution {
public:
    const int INF = 1e6;
    int best_path = INT_MIN;

    int dfs(TreeNode *root) {
        if (root == nullptr) {
            return -INF;
        }

        int left_child = dfs(root->left), right_child = dfs(root->right);
        int candidat = root->val;

        if (left_child < 0) {
            left_child = 0;
        }
        if (right_child < 0) {
            right_child = 0;
        }

        candidat += right_child + left_child;
        best_path = max(best_path, candidat);
    
        return root->val + max(left_child, right_child);    
    }

    int maxPathSum(TreeNode* root) {
        dfs(root);

        return best_path;
    }
};