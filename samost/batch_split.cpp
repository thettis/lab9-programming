#include <iostream>
#include <vector>

std::vector<std::vector<int>> batch(const std::vector<int>& v, size_t size) {
    std::vector<std::vector<int>> result;
    for (size_t i = 0; i < v.size(); i += size) {
        size_t end = std::min(i + size, v.size());
        std::vector<int> part(v.begin() + i, v.begin() + end);
        result.push_back(part);
    }
    return result;
}

int main() {
    std::vector<int> v = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
    for (const auto& part : batch(v, 3)) {
        std::cout << "[ ";
        for (int x : part) std::cout << x << " ";
        std::cout << "]\n";
    }
    return 0;
}
