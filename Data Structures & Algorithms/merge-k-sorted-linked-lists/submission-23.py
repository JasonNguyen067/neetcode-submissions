# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None

        # The algorithm involves looping over two at the same time 

        # Then we will have a helper method that compares the two lists as input with a for loop 
        # The while loop will continue to halve at logn until the entire list becomes one

        # You compare the values until the are just the same size or smaller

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

        # For this solution it doesn't really matter in which order you do it 
        # You continue to forward iterating it and comparing two list at a time 
        # You then put it back into lists until you have one index left


        # Time complexity is O(NLOG(K)) N indicating nodes each round and K indicating the number of rounds log halves
        # Space complexity is O(K) for big o complexity but however at most that merged ever stores is K / 2 for the 
        # first round in merged where the output space is halved
 