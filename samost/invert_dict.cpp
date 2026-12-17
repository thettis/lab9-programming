// СР 4: инверсия словаря (значение -> список ключей).

#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    std::map<std::string, std::string> original = {
        {"a", "1"}, {"b", "2"}, {"c", "1"}, {"d", "3"}};

    std::map<std::string, std::vector<std::string>> inverted;
    for (const auto& pair : original) {
        inverted[pair.second].push_back(pair.first);
    }

    for (const auto& pair : inverted) {
        std::cout << pair.first << ": ";
        for (const auto& key : pair.second) std::cout << key << " ";
        std::cout << "\n";
    }
    return 0;
}
