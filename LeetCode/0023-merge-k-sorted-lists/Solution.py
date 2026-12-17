# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        k = len(lists)
        if k == 0:
            return
        if k == 1:
            return lists[0]
        
        pq = []
        dummy = ListNode(0)
        cur = dummy
        for i,node in enumerate(lists):
            if node:
                heapq.heappush(pq,(node.val,i,node))
        
        while pq:
            val,idx,pop = heapq.heappop(pq)
            cur.next = pop
            cur = cur.next
            if pop.next:
                heapq.heappush(pq,(pop.next.val,idx,pop.next))
        
        return dummy.next
        
        


        