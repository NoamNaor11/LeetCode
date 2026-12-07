# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # None lists
        if list1 == None and list2 == None:
            return None
        if list1 == None:
            return list2
        if list2 == None:
            return list1
        
        # Getting the header
        if list1.val < list2.val:
            curr = list1
            list1 = list1.next
        else:
            curr = list2
            list2 = list2.next

        # saving the head of the merged list for returning it later
        head = curr

        # as long as the lists not None, in each iteration deciding which next node to pick
        # from the two lists
        while list1 != None and list2 != None:
            if list1.val < list2.val:
                curr.next = list1
                curr = curr.next
                list1 = list1.next
                
            else:
                curr.next = list2
                curr = curr.next
                list2 = list2.next

        # If we didn't finished going over one of the lists
        while list1:
            curr.next = list1
            curr = curr.next
            list1 = list1.next
        while list2:
            curr.next = list2
            curr = curr.next
            list2 = list2.next

        # Returning the head of the merged list
        return head