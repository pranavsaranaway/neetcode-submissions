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
    ListNode* mergeTwoLists(ListNode* list1, ListNode* list2) {
        if (list1 == nullptr) { return list2; }
        if (list2 == nullptr) { return list1; }
        ListNode* curr1 = list1;
        ListNode* curr2 = list2;
        ListNode* hp = new ListNode{0,nullptr};
        ListNode* tail = hp;
        while(curr1 != nullptr and curr2!= nullptr){
            if (curr1->val <= curr2->val){
                ListNode* nextNode = curr1->next;
                tail->next = curr1;
                curr1 = nextNode;
                tail = tail->next;
            }
            else if (curr2->val < curr1->val){
                ListNode* nextNode = curr2->next;
                tail->next = curr2;
                curr2 = nextNode;
                tail = tail->next;
            }
        }
        if (curr1 == nullptr){
            tail->next = curr2;
        }
        else if(curr2 == nullptr){
            tail->next = curr1;
        }
        return hp->next;
    }
};
