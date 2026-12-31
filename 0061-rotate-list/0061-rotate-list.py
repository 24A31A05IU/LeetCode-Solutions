# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def findnode(self,head,steps):
        temp = head 
        for i in range(steps):
            temp = temp.next
        return temp
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next:
            return head
        temp = head 
        size = 1
        while temp.next:
            temp = temp.next
            size+=1
        temp.next = head
        k = k % size 
        if k == 0:
            temp.next = None
            return head
        nextnode = self.findnode(head,size-k-1)
        head = nextnode.next
        nextnode.next = None
        return head
  
        