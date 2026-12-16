// Задание 4 (вариант 3): количество уникальных слов в тексте (std::set).

#include <cctype>
#include <iostream>
#include <set>
#include <string>

bool isWordByte(unsigned char c) {
    return c >= 0x80 || std::isalnum(c) != 0;
}

std::string toLowerUtf8(const std::string& s) {
    std::string result = s;
    for (size_t i = 0; i < result.size(); ++i) {
        unsigned char c = static_cast<unsigned char>(result[i]);
        if (c < 0x80) {
            result[i] = static_cast<char>(std::tolower(c));
        } else if (c == 0xD0 && i + 1 < result.size()) {
            unsigned char next = static_cast<unsigned char>(result[i + 1]);
            if (next >= 0x90 && next <= 0xAF) {
                result[i + 1] = static_cast<char>(next + 0x20);
            } else if (next == 0x81) {
                result[i] = static_cast<char>(0xD1);
                result[i + 1] = static_cast<char>(0x91);
            }
            ++i;
        } else if (c == 0xD1 && i + 1 < result.size()) {
            ++i;
        }
    }
    return result;
}

std::set<std::string> uniqueWords(const std::string& text) {
    std::set<std::string> words;
    std::string current;
    for (unsigned char c : text) {
        if (isWordByte(c)) {
            current.push_back(static_cast<char>(c));
        } else if (!current.empty()) {
            words.insert(toLowerUtf8(current));
            current.clear();
        }
    }
    if (!current.empty()) {
        words.insert(toLowerUtf8(current));
    }
    return words;
}

int main() {
    const std::string text =
        "Python - это язык. Python удобен, а язык программирования Python мощен.";

    std::set<std::string> unique = uniqueWords(text);

    std::cout << "Текст: " << text << "\n";
    std::cout << "Уникальных слов: " << unique.size() << "\n";
    std::cout << "Уникальные слова: ";
    bool first = true;
    for (const auto& word : unique) {
        if (!first) std::cout << ", ";
        std::cout << word;
        first = false;
    }
    std::cout << "\n";
    return 0;
}
