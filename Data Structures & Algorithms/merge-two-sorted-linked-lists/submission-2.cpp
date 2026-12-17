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
        ListNode* hp = new ListNode(0);
        const ListNode* curr1 = list1;
        const ListNode* curr2 = list2;
        ListNode* headCurr = hp;
        while (curr1 != nullptr and curr2!= nullptr){
            if (curr1->val < curr2->val){
                ListNode* newNode = new ListNode{curr1->val,nullptr};
                headCurr->next = newNode;
                curr1 = curr1->next;
            }
            else{
                ListNode* newNode = new ListNode{curr2->val,nullptr};
                headCurr->next = newNode;
                curr2 = curr2->next;
            }
            headCurr = headCurr->next;
        }
        if (curr1 == nullptr){
            while(curr2 != nullptr){
                ListNode* newNode = new ListNode{curr2->val,nullptr};
                headCurr->next = newNode;
                curr2 = curr2->next;
                headCurr = headCurr->next;
            }
        }
        else if (curr2 == nullptr){
            while(curr1!= nullptr){
                ListNode* newNode = new ListNode{curr1->val,nullptr};
                headCurr->next = newNode;
                curr1 = curr1->next;
                headCurr = headCurr->next;
            }
        }
    return hp->next;
        
    }
};
