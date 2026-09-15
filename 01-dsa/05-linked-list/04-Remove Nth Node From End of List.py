'''
19. Remove Nth Node From End of List

Given the head of a linked list, remove the nth node from the end of the list and return its head.
'''

#solution
'''
Better — Two Passes

Idea

First pass:

    Find the length of the list.

    length = L

Then:

    remove_index_from_start = L - n

Make a second traversal to reach the previous node and remove the target.
'''

# Code
class Solution:
    def removeNthFromEnd(self,head,n):

        length = 0
        curr = head

        # First pass: find length
        while curr:
            length += 1
            curr = curr.next

        # Remove head
        if n == length:
            return head.next

        # Find node before target
        curr = head

        for _ in range(length - n - 1):
            curr = curr.next

        # Remove target
        curr.next = curr.next.next

        return head


#optimal solution
'''
3. ⭐ Optimal — Fast & Slow Pointer


The trick is:
    Keep fast exactly n nodes ahead of slow.

Then move both at the same speed.

When fast reaches the end, slow will be just before the node we need to remove.
'''

class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self,head,n) :

        dummy = ListNode(0)
        dummy.next = head

        slow = dummy
        fast = dummy

        # Create a gap of n nodes
        for _ in range(n):
            fast = fast.next

        # Move both pointers
        while fast.next:
            slow = slow.next
            fast = fast.next

        # Remove nth node from the end
        slow.next = slow.next.next

        return dummy.next