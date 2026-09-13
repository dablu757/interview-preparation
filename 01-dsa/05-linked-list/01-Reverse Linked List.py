'''
206. Reverse Linked List

Given the head of a singly linked list, reverse the list, and return the reversed list.

'''
#solution

'''
Maintain 3 pointers:

    prev
    curr
    next

At every step:
    1. Save the next node.
    2. Reverse curr.next.
    3. Move prev forward.
    4. Move curr forward.
'''

#iterative code
from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        return prev



#recursive code
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head or not head.next:
            return head

        new_head = self.reverseList(head.next)

        head.next.next = head
        head.next = None

        return new_head