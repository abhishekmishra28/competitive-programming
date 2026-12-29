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

    int t = 1;
    cin >> t;
    int cnt = 0;
    int ans = 0;
    while (t--) {
        int a,b;
        cin>>a>>b;
        cnt -= a;
        cnt += b;
        if(cnt>ans) ans = cnt;
    }
    cout<<ans;

    return 0;
}