# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

# Idea 1: reverse the pointers, the pointer which starts the loop will now be the endpoint
# Now we can get the lenght of the list. reverse again the pointers and go over N + 1 nodes
# If there was a loop it will succseed, if not, we will hit None.
# Idea 2: the turtle and the rabbit algorithem.
# Will advance one step at a time in one pointer, and two steps in the other.
# If there's a loop, when they'll both be in it, the faster one will be closer by one step each time
# That's why at some O(N) time they'll meet and we'll return true.
# Otherwise, the faster one will hit a none sometime and we'll return false.
class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if head == None or head.next == None:
            return False
        slow = head
        fast = head
        # If fast == None, we'll exit the loop and won't even check the fast.next, preventing doing a None.next error
        while fast != None and fast.next != None:
            fast = fast.next.next
            slow = slow.next
            if slow == fast:
                return True
        return False
        