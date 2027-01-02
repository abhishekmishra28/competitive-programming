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

    string str;
    getline(cin,str);
    unordered_set<char> st;
    for(int i=1;i<str.size()-1;i+=3){
        st.insert(str[i]);
    }
    cout<<st.size();
    return 0;
}