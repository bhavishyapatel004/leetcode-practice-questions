# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        slow=head
        fast=head
        #base case
        if head==None or head.next==None:
            return True
        # find mid value
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next
        # reverse linked list to check
        def reverse_linked_list(head):
            prev=None
            curr=head

            while curr:
                temp=curr.next
                curr.next=prev
                prev=curr
                curr=temp
            return prev
        second_com=reverse_linked_list(slow)

        c1=head
        c2=second_com

        while c1 and c2:
            if c1.val!=c2.val:
                return False
            c1=c1.next
            c2=c2.next
        return True