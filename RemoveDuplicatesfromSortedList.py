# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        i=head
        if head==None:
            return 
        while i.next!=None:
            if i.val==i.next.val:
                i.next=i.next.next
            else:
                i=i.next    
        return head    
