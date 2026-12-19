/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    void reorderList(ListNode* head) {
        if (head == nullptr) {return;}
        ListNode* fast = head;
        ListNode* slow = head;
        while(fast != nullptr && fast->next!= nullptr){
            fast= fast->next->next;
            slow = slow->next;
        }
        ListNode* l2 = slow->next;
        slow->next = nullptr;
        ListNode* l1 = head;

        // reverse l2
        ListNode* curr = l2;
        ListNode* prev = nullptr;
        ListNode* next = nullptr;
        while(curr != nullptr){
            next = curr->next;
            curr->next = prev;
            prev = curr;
            curr = next;
        }
        l2 = prev; // set l2 to be the head of the reversed list

        ListNode* curr1 = l1;
        ListNode* curr2 = l2;
        while(curr1 != nullptr && curr2 != nullptr){
            ListNode* curr1Next = curr1->next;
            ListNode* curr2Next = curr2->next;
            curr1->next = curr2;
            curr2->next = curr1Next;
            curr1= curr1Next;
            curr2= curr2Next;

        }

    }
};
