class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def serialize(node, tokens):
            if not node:
                tokens.append("#")
                return
            tokens.append(f"^{node.val}")
            serialize(node.left, tokens)
            serialize(node.right, tokens)

        root_tokens, sub_tokens = [], []
        serialize(root, root_tokens)
        serialize(subRoot, sub_tokens)

        return "".join(sub_tokens) in "".join(root_tokens)