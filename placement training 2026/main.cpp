#include <iostream>
using namespace std;
int catalan(int n) {
    // Base case
    if (n == 0 || n == 1)
        return 1;
    int res = 0;
    for (int i = 0; i < n; i++) {
        res += catalan(i) * catalan(n - i - 1);
    }
    return res;
}
int main() {
    int n;
    cout << "Enter number of terms: ";
    cin >> n;
    cout << "Catalan Series: ";
    for (int i = 0; i < n; i++) {
        cout << catalan(i) << " ";
    }
    cout << endl;
    return 0;
}
