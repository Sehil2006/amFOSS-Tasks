
#include <iostream>
#include <vector>
#include <algoritham>
using namespace std;
int main(){
	vector<int>nums;
	vector<vector<int>> triplet;
        vector<int> store;
        int n = nums.size();
        sort(nums.begin(), nums.end());

        for (int i = 0 ; i < (n - 2); i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            int left = i + 1;
            int right = n - 1;
            while (left < right) {
                if (nums[left] + nums[right] == (-nums[i])) {
                    store = {nums[i], nums[left], nums[right]};
                    triplet.push_back(store);
                    while (left < right && nums[left] == nums[left + 1]) left++;
                    while (left < right && nums[right] == nums[right - 1]) right--;
                    left++;
                    right--;        
                    store.clear();
                }
                else if (nums[left] + nums[right] < (-nums[i])) {
                    left++;
                }
                else {
                    right--;
                }
            }
        }
        return triplet;
}
