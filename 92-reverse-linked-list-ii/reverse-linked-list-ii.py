# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        if not head or left == right:
            return head

        dummy = ListNode(0, head)
        prev = dummy

        # Move `prev` to the node immediately before position `left`
        for _ in range(left - 1):
            prev = prev.next

        # `curr` stays at the original `left` node (becomes tail of reversed segment)
        curr = prev.next

        # Splice `right - left` subsequent nodes right after `prev`
        for _ in range(right - left):
            node_to_move = curr.next
            curr.next = node_to_move.next
            node_to_move.next = prev.next
            prev.next = node_to_move

        return dummy.next