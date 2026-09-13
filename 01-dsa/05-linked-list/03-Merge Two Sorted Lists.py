'''
21. Merge Two Sorted Lists

You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The list should be made by splicing together 
the nodes of the first two lists.

Return the head of the merged linked list.
'''

#solution: Iterative Approach
'''
Idea

    Use a dummy node:

    dummy → ...
            ↑
            curr

Then compare the current nodes of both lists:

if list1.val <= list2.val:
    curr.next = list1
    list1 = list1.next
else:
    curr.next = list2
    list2 = list2.next
'''

#code
class ListNode:
    def __init__(self, val = 0, next = None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self,list1,list2):

        dummy = ListNode(0)
        curr = dummy

        while list1 and list2:

            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next

            curr = curr.next

        # Attach remaining nodes
        if list1:
            curr.next = list1
        else:
            curr.next = list2

        return dummy.next


#recuesive solution
class Solution:
    def mergeTwoLists(self,list1,list2):

        if not list1:
            return list2

        if not list2:
            return list1

        if list1.val <= list2.val:
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoLists(list1, list2.next)
            return list2