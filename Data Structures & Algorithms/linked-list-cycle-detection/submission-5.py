# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        nodeF, nodeS = head, head

        while nodeF and nodeF.next:
            nodeF = nodeF.next.next
            nodeS = nodeS.next
            if nodeF == nodeS:
                return True
            # if nodeF.next:
            #     nodeF = nodeF.next.next
            # else:
            #     nodeF = None
        
        return False

            