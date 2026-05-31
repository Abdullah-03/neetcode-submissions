/**
 * Definition for a binary tree node.
 * class TreeNode {
 *     constructor(val = 0, left = null, right = null) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */

class Solution {
    /**
     * @param {TreeNode} root
     * @return {boolean}
     */
    isValidBST(root, min = null, max = null) {
        if (root === null)
            return true;
        
        // If the current node's value violates the min/max constraints, return false
        if (min !== null && root.val <= min) return false;
        if (max !== null && root.val >= max) return false;

        // Recursively check the left and right subtrees
        return this.isValidBST(root.left, min, root.val) &&
               this.isValidBST(root.right, root.val, max);
    }
}

