#include <iostream>
using namespace std;

#define N 4

int maze[N][N] = {
    {1, 0, 0, 0},
    {1, 1, 0, 1},
    {0, 1, 0, 0},
    {1, 1, 1, 1}
};

int solution[N][N] = {0};

void solve(int x, int y) {

    // If destination reached
    if (x == N - 1 && y == N - 1) {
        solution[x][y] = 1;
        return;
    }

    // Check if inside maze and path is open
    if (x < N && y < N && maze[x][y] == 1) {

        solution[x][y] = 1;

        // Move Down
        solve(x + 1, y);

        // Move Right
        solve(x, y + 1);
    }
}

int main() {

    solve(0, 0);

    cout << "Path matrix:\n";

    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            cout << solution[i][j] << " ";
        }
        cout << endl;
    }

    return 0;
}
