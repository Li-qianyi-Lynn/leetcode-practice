# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        if not head:
            return
        
        small = ListNode(0)
        s_temp = small
        large = ListNode(0)
        l_temp = large
        
        temp = head
        while temp:
            if temp.val < x:
                s_temp.next = temp
                s_temp = s_temp.next 
            else:
                l_temp.next = temp
                l_temp = l_temp.next
            
            temp = temp.next
        
        s_temp.next = large.next
        l_temp.next = None

        return small.next



        