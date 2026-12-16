class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        prev = None
        curr = head

        while curr:
            nxt = curr.next  # save next node before breaking the link
            curr.next = prev # flip pointer backward
            prev = curr      # advance prev
            curr = nxt       # advance curr

        return prev