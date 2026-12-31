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

    string s;
    cin >> s;

    int lucky_digits = 0;
    for (char c : s) {
        if (c == '4' || c == '7') {
            lucky_digits++;
        }
    }

    if (lucky_digits == 4 || lucky_digits == 7) {
        cout << "YES\n";
    } else {
        cout << "NO\n";
    }
    return 0;
}