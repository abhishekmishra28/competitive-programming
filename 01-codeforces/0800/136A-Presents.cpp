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
    cin >> n;
    vi arr(n+1), ans(n+1);
    for(int i=1;i<=n;i++){
        cin>>arr[i];
        ans[arr[i]]=i;
    }
    
    for(int i=1;i<=n;i++){
        cout<<ans[i]<<" ";
    }

    return 0;
}