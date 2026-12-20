class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if not head or not head.next:
            return head

        # 1. Count length
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        dummy = ListNode(0, head)
        size = 1

        # 2. Bottom-up merge
        while size < length:
            prev = dummy
            curr = dummy.next

            while curr:
                left = curr
                right = self._split(left, size)
                curr = self._split(right, size)

                merged_head, merged_tail = self._merge(left, right)
                prev.next = merged_head
                prev = merged_tail

            size <<= 1

        return dummy.next

    def _split(self, head: ListNode | None, size: int) -> ListNode | None:
        for _ in range(size - 1):
            if not head:
                break
            head = head.next
        if not head:
            return None
        rest = head.next
        head.next = None
        return rest

    def _merge(self, l1: ListNode | None, l2: ListNode | None):
        dummy = ListNode(0)
        tail = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        tail.next = l1 or l2
        while tail.next:
            tail = tail.next
        return dummy.next, tail