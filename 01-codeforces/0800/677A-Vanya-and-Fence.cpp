#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ull = unsigned long long;
using ld = long double;
using pii = pair<int, int>;
using pll = pair<ll, ll>;
using vi = vector<int>;
using vll = vector<ll>;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n,h;
    cin>>n>>h;
    vector<int> arr(n);
    for(auto &i : arr){
        cin>>i;
    }
    int width = 0;
    for(auto x : arr){
        if(x>h) width+=2;
        else width += 1;
    }
    cout<<width;
    return 0;
}