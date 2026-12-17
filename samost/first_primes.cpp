// СР 6: первые N простых чисел (вектор и цикл).

#include <iostream>
#include <vector>

bool isPrime(int n) {
    if (n < 2) return false;
    for (int d = 2; d * d <= n; ++d) {
        if (n % d == 0) return false;
    }
    return true;
}

int main() {
    int n = 20;
    std::vector<int> primes;
    for (int x = 2; (int)primes.size() < n; ++x) {
        if (isPrime(x)) primes.push_back(x);
    }
    for (int p : primes) std::cout << p << " ";
    std::cout << "\n";
    return 0;
}
