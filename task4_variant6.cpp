// Задание 4 (вариант 6): менеджер задач и вывод невыполненных задач.

#include <iostream>
#include <stdexcept>
#include <map>
#include <string>
#include <vector>

void addTask(std::map<std::string, bool>& tasks, const std::string& name,
             bool done = false) {
    tasks[name] = done;
}

void completeTask(std::map<std::string, bool>& tasks, const std::string& name) {
    auto it = tasks.find(name);
    if (it == tasks.end()) {
        throw std::runtime_error("Задача не найдена: " + name);
    }
    it->second = true;
}

std::vector<std::string> pendingTasks(const std::map<std::string, bool>& tasks) {
    std::vector<std::string> pending;
    for (const auto& [name, done] : tasks) {
        if (!done) {
            pending.push_back(name);
        }
    }
    return pending;
}

int main() {
    std::map<std::string, bool> tasks = {
        {"Сделать лабораторную №9", true},
        {"Написать отчёт", false},
        {"Выучить словари", false},
        {"Сделать зарядку", true},
        {"Проверить почту", false},
    };
    addTask(tasks, "Купить тетрадь");
    completeTask(tasks, "Написать отчёт");

    std::cout << "Все задачи:\n";
    for (const auto& [name, done] : tasks) {
        std::cout << "  [" << (done ? "выполнено" : "не выполнено")
                  << "] " << name << "\n";
    }

    std::cout << "\nНевыполненные задачи:\n";
    for (const auto& name : pendingTasks(tasks)) {
        std::cout << " - " << name << "\n";
    }
    return 0;
}
