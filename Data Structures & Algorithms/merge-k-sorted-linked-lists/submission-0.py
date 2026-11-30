# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val, next):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        
        while len(lists) > 1:
            merged = []

            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i+1] if len(lists) > (i + 1) else None
                merged.append(self.mergeTwoList(l1,l2))
            
            lists = merged
        
        return lists[0]

    def mergeTwoList(self, l1, l2):
        dummy = temp = ListNode(0, None)


        while l1 and l2:
            if l1.val < l2.val:
                temp.next = l1
                temp = temp.next
                l1 = l1.next
            else:
                temp.next = l2
                temp = temp.next
                l2 = l2.next
            
        if l1:
            temp.next = l1
        
        elif l2:
            temp.next = l2
        
        return dummy.next
            

