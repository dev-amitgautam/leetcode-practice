# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def reverseUtil(self, curr, prev):
        if curr is None:
            return prev

        next_node = curr.next
        curr.next = prev

        return self.reverseUtil(next_node, curr)

    def isPalindrome(self, head: ListNode | None) -> bool:

        slow = head
        fast = head
        curr = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        revNewNode = self.reverseUtil(slow, None)

        while revNewNode:
            if curr.val != revNewNode.val:
                return False

            curr = curr.next
            revNewNode = revNewNode.next
        return True
        