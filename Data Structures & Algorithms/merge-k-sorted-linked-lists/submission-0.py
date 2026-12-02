# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        tuples = [(head.val, i ,head) for i, head in enumerate(lists) if head]

        heapq.heapify(tuples)

        dummy = ListNode()

        tail = dummy

        while tuples:

            val, i, head = heapq.heappop(tuples)

            tail.next = head

            tail = tail.next

            if head.next:
                heapq.heappush(tuples,(head.next.val, i, head.next))
        
        return dummy.next
