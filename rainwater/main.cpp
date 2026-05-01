#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
class Solution{
public:
    int maxWater(vector<int> &arr){
    int n=arr.size();
    int L[n];
    int R[n];
    L[0]=arr[0];
    R[n-1]=arr[n-1];
    for(int i=1;i<n;i++){
        L[i]=max(L[i-1],arr[i]);//left
    }
    for(int i=n-2;i>=0;i--){
        R[i]=max(R[i+1],arr[i]);//right

    }
    int res=0;
    for(int i=0;i<n;i++){
        res=res+(min(L[i],R[i])-arr[i]);
    }
    return res;
    }
};



