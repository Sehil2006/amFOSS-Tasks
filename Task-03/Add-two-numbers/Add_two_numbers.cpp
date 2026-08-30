#include <iostream>
#include <vector>
using namespace std;
int main(){
	int n , m , max, entry,sum;
	vector <int> l1, l2;
	cout<< "how many number in list 1 : ";
	cin>>n;
	cout<< "\nhow many number in list 2 : ";
	cin>>m;
	if(n>=m){
		max = n;
		cout<<"\nlist 1 entry number:";
		for (int t = 0; t<n; t++){
			cin>>entry;
			l1.push_back(entry);
		}
		for (int t = 0; t<m; t++){
			cout<<"list 2 entry number:";
			cin>>entry;
			l2.push_back(entry);
		}
		while(n>m){
			m++;
			l2.push_back(0);
		}
	}
	else{
		max = m;
			for (int t = 0; t<n; t++){
				cout<<"list 1 entry number:";
				cin>>entry;
				l1.push_back(entry);
		}
			for (int t = 0; t<m; t++){
				cout<<"list 2 entry number:";
				cin>>entry;
				l2.push_back(entry);
		}
		
		while(m>n){
			n++;
			l1.push_back(0);
		}
	}
	int y = 0;
	vector <int> out;
	for (int i = 0 ; i<max ; i++){
		sum = l1[i] + l2[i] + y;
		y = sum / 10;
		out.push_back(sum % 10);
	}
	if (y > 0) {             
        out.push_back(y);
    }
	int las = out.size();
	
	for (int j = 0; j<las;j++){
		cout<<out[j]<<" ";
	}
	return 0;
}
