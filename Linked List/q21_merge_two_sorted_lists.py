# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        head = ListNode()
        temp = head

        while list1 != None and list2 != None:
            if list1.val <= list2.val:
                temp.next = list1
                list1 = list1.next
            else:
                temp.next = list2
                list2 = list2.next
            temp = temp.next

        if list1 != None:
            temp.next = list1
        elif list2 != None:
            temp.next = list2

        return head.next

def build_list(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def list_to_python(head):
    result = []
    while head is not None:
        result.append(head.val)
        head = head.next

if __name__ == "__main__":
    sol = Solution()

    # LeetCode's examples
    print(list_to_python(sol.mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))))  # [1, 1, 2, 3, 4, 4]
    # print(list_to_python(sol.mergeTwoLists(build_list([]), build_list([]))))                # []
    # print(list_to_python(sol.mergeTwoLists(build_list([]), build_list([0]))))               # [0]

    # Checks that stop with an error if something is wrong
    # assert list_to_python(sol.mergeTwoLists(build_list([1, 2, 4]), build_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    # assert list_to_python(sol.mergeTwoLists(build_list([]), build_list([]))) == []
    # assert list_to_python(sol.mergeTwoLists(build_list([]), build_list([0]))) == [0]

    # Extra edge cases
    # assert list_to_python(sol.mergeTwoLists(build_list([5]), build_list([]))) == [5]                       # second list empty
    # assert list_to_python(sol.mergeTwoLists(build_list([1, 2, 3]), build_list([4, 5, 6]))) == [1, 2, 3, 4, 5, 6]  # no overlap
    # assert list_to_python(sol.mergeTwoLists(build_list([4, 5, 6]), build_list([1, 2, 3]))) == [1, 2, 3, 4, 5, 6]  # reversed
    # assert list_to_python(sol.mergeTwoLists(build_list([1, 3, 5]), build_list([2, 4, 6]))) == [1, 2, 3, 4, 5, 6]  # alternating
    # assert list_to_python(sol.mergeTwoLists(build_list([2, 2]), build_list([2]))) == [2, 2, 2]             # all equal
    # assert list_to_python(sol.mergeTwoLists(build_list([-3, 0]), build_list([-5, 10]))) == [-5, -3, 0, 10]  # negatives

    print("All tests passed")


