import re

lines = []
with open("logs.txt", encoding="utf-8") as f:
    lines = f.readlines()

unique_ips = set()
ok_count = {}

for line in lines:
    match = re.match(r"\[(.+)\] \[(\d+)\]", line)
    if match:
        ip = match.group(1)
        status = match.group(2)
        unique_ips.add(ip)
        if status == "200":
            ok_count[ip] = ok_count.get(ip, 0) + 1

print("Уникальные IP:", sorted(unique_ips))
print("Запросы 200:", ok_count)
