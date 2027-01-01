# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        while len(lists) > 1:
            
            merged = []

            for i in range(0, len(lists), 2):
                firstList = lists[i]
                secondList = lists[i + 1] if i + 1 < len(lists) else None

                merged.append(self.listMerger(firstList, secondList))

            lists = merged


        return lists[0]


    def listMerger(self, l1, l2):
        dummy = ListNode()
        curr = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next

            curr = curr.next

        curr.next = l1 if l1 else l2

        return dummy.next

    # Time complexity is O(NLOG(K)) N representing total nodes LOGK representing rounds K representing linked list
    # Space complexity is O(K) K/2 being the most linked list it ever stores after the first round split