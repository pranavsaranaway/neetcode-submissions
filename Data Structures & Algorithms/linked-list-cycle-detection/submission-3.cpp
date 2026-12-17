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
    bool hasCycle(ListNode* head) {
        if (head == nullptr) { return false;}
        const ListNode* hare = head;
        const ListNode* turtle = head;
        while(hare != nullptr && hare->next != nullptr){
            
            hare = hare->next->next;
            turtle = turtle->next;
            if (turtle == hare) {
                return true;
            }

        }
        return false;
        
    }
};
