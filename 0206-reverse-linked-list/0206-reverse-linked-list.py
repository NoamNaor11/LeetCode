# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        # Empty list
        if head == None:
            return None
        # Initializing helper variables
        prev_node = head.next
        curr_node = head
        head.next = None

        # Stopping when we hit the last node
        while prev_node != None:
            # Using x as a temp var to help re-adjust the pointers
            x = prev_node.next
            prev_node.next = curr_node
            curr_node = prev_node
            prev_node = x
        # Setting the final header and returning it
        head = curr_node
        return head