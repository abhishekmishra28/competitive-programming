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

    int n;
    cin>>n;
    unordered_set<int> levels;
    
    int p,q;
    cin>>p;
    for(int i=0;i<p;i++){
        int x;
        cin>>x;
        levels.insert(x);
    }
    cin>>q;
    for(int i=0;i<q;i++){
        int x;
        cin>>x;
        levels.insert(x);
    }
    if(levels.size()==n){
        cout<<"I become the guy.";
    }
    else cout<<"Oh, my keyboard!";

    return 0;
}