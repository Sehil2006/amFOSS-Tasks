#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int main(){
	vector<int> nums = {0,0,0};
	vector<int> store;
	vector<vector<int>> triplet;
	int size = nums.size();
	for (int i = 0 ; i<size;i++){
		for (int j = i+1; j<size;j++){
			for( int k = j+1 ; k<size;k++){
				if((nums[i] + nums[j]+ nums[k])== 0){
						store.push_back(nums[i]);
						store.push_back(nums[j]);
						store.push_back(nums[k]);
						sort(store.begin(),store.end());
						if(find(triplet.begin(),triplet.end(),store)==triplet.end()){
							triplet.push_back(store);
						}
						
						store.clear();
				}
			}
		}
	}
	for (int i = 0 ; i<int(triplet.size()) ; i++){
		cout<<"[ ";
		for (int j =0 ; j<int(triplet[i].size()); j++){
			cout<<triplet[i][j]<<" ";
			}
		cout<<" ]";
	}
}
