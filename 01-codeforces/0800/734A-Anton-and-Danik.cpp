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
    string s;
    for(int i=0;i<n;i++){
        char ch;
        cin>>ch;
        s.push_back(ch);
    }
    int i=0;
    int a=0,d=0;
    while(i<n){
        if(s[i]=='A') a++;
        else d++;
        i++;
    }
    if(a>d) cout<<"Anton";
    else if(a<d) cout<<"Danik";
    else cout<<"Friendship";

    return 0;
}