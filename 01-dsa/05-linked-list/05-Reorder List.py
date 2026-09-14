'''
143. Reorder List

You are given the head of a singly linked-list. The list can be represented as:

L0 → L1 → … → Ln - 1 → Ln
Reorder the list to be on the following form:

L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …
You may not modify the values in the list's nodes. Only nodes themselves may be changed.
'''

#solution
'''
1. Find the middle of the list (using Slow & Fast pointers).
2. Reverse the second half of the list.
3. Merge the two halves alternately.
'''


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head or not head.next:
            return

        # -----------------------------------------------------------
        # Step 1: Find the middle of the linked list
        # -----------------------------------------------------------
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # -----------------------------------------------------------
        # Step 2: Reverse the second half of the list
        # -----------------------------------------------------------
        # 'slow' is the start of the second half
        prev = None
        curr = slow.next
        slow.next = None  # Cut the first half from the second half

        while curr:
            next_temp = curr.next
            curr.next = prev
            prev = curr
            curr = next_temp
        
        # 'prev' is now the head of the reversed second half

        # -----------------------------------------------------------
        # Step 3: Merge the two halves alternately
        # -----------------------------------------------------------
        first = head
        second = prev

        while second:
            tmp1, tmp2 = first.next, second.next
            
            first.next = second
            second.next = tmp1
            
            first = tmp1
            second = tmp2
