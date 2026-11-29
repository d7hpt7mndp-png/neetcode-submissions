# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next # begin of seond half of the list
        # before reverse second half of the list, split the list into two

        prev = slow.next = None
        # reverse second part of the list
        '''
        second — the node you’re currently flipping
        prev — the node behind you, which is where the flipped arrow should point
        tmp — the node ahead, saved before you flip, because flipping destroys your only path forward
        prev = second means “the node I just flipped becomes the one behind me.”
        '''
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp

        # merge two halfs
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2

        

        