#include <iostream>
using namespace std;
int main()
{	
	int n;
	int arr[10];
	cout<<"how many numbers : ";
	cin>>n;
	cout<<"\n";
	cout<<"first numbers : ";
	
	for (int k = 0 ;k<n;k++ ){
		cin>>arr[k];
		cout<<"next number ";
	}
	int target;
	cout<<"\ntarget : ";
	cin>>target;
	int ind[10];
	for(int i = 0;i<n;i++){
		for(int j = i+1;j<n;j++){
			if (arr[i]+arr[j] == target){
				ind[0]=i;
				ind[1]=j;
				cout<< "\ncombinations are "<<ind[0]<<" and "<< ind[1];
			}
		}
	}
	return 0;
}
