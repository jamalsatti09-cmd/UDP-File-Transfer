#include <iostream>
using namespace std;
int main(){
	int size;
	cout<<"Enter the sizeof an array: ";
	cin>>size;
//	int* myArray = new int [size];
	int myArray[size];
	int *ptr = myArray;
	for(int i=0; i<size; i++){
		cin>>myArray[i];
	}
	
	for(int i=0; i<size; i++){
		cout<<"Array ["<<i<<"] = "<<myArray[i]<<endl;
	}
	
	cout<<myArray[0]<<endl;
	cout<<myArray<<endl;
	cout<<ptr<<endl;
	cout<<*ptr<<endl;
	cout<<*(ptr+1)<<endl;
	
//	delete[] myArray;
	return 0;
}
