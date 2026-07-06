# StudySmart Homework Planner

subjects = []


def line():
    print("=" * 60)


def priority_score(diff, days):
    return diff * 10 + max(0, (8 - days) * 8)


def estimate_time(diff):
    return diff * 15 + 5


line()
print("STUDYSMART HOMEWORK PLANNER")
line()

while True:
    e = input("Energy (1=High, 2=Medium, 3=Low): ")
    if e in ["1", "2", "3"]:
        break

while True:
    try:
        available_time = int(input("Minutes available today: "))
        if available_time > 0:
            break
    except ValueError:
        pass

while True:
    try:
        sh = int(input("Start hour (24h): "))
        sm = int(input("Start minute: "))
        if 0 <= sh <= 23 and 0 <= sm <= 59:
            break
    except ValueError:
        pass

while True:
    try:
        total = int(input("How many tasks? "))
        if total > 0:
            break
    except ValueError:
        pass

for i in range(total):
    print("\nTask", i + 1)

    name = input("Subject: ")

    while True:
        try:
            d = int(input("Difficulty (1-5): "))
            if 1 <= d <= 5:
                break
        except ValueError:
            pass

    while True:
        try:
            days = int(input("Days until due: "))
            if days >= 0:
                break
        except ValueError:
            pass

    s = priority_score(d, days)

    subjects.append({
        "name": name,
        "difficulty": d,
        "days": days,
        "score": s,
        "time": estimate_time(d),
        "completed": False
    })

subjects.sort(key=lambda x: x["score"], reverse=True)

if e == "1":
    subjects.sort(key=lambda x: x["score"], reverse=True)
elif e == "3":
    subjects.sort(key=lambda x: x["score"])

remaining = available_time
today = []
tomorrow = []

for t in subjects:
    if t["time"] <= remaining:
        today.append(t)
        remaining -= t["time"]
    else:
        tomorrow.append(t)

balanced = []
used = []

while len(balanced) < len(today):
    prev = balanced[-1]["name"] if balanced else ""
    moved = False

    for t in today:
        if t in used:
            continue

        if t["name"] != prev:
            balanced.append(t)
            used.append(t)
            moved = True
            break

    if not moved:
        for t in today:
            if t not in used:
                balanced.append(t)
                used.append(t)
                break

today = balanced

line()
print("TODAY'S STUDY PLAN")
line()

current = sh * 60 + sm
total_time = 0

for t in today:
    total_time += t["time"]

    start = current
    finish = current + t["time"]

    print("\n" + t["name"])
    print("Priority:", t["score"])
    print("Start : %02d:%02d" % (start // 60, start % 60))
    print("Finish: %02d:%02d" % (finish // 60, finish % 60))

    print("Timetable:")

    rem = t["time"]

    while rem > 25:
        print("  Study 25 mins")
        print("  Break 5 mins")
        rem -= 25

    print("  Study %d mins" % rem)

    current = finish + 5

h = total_time // 60
m = total_time % 60

if h:
    print("\nTotal Estimated Study Time: %d hour(s) %d minute(s)" % (h, m))
else:
    print("\nTotal Estimated Study Time: %d minute(s)" % m)

print("\nMoved to Tomorrow:")
for t in tomorrow:
    print(t["name"])

line()
print("COMPLETION")
line()

done = 0

for t in today:
    a = input("Completed %s? (Y/N): " % t["name"]).upper()

    if a == "Y":
        done += 1
    else:
        t["score"] += 20

line()
print("PRODUCTIVITY REPORT")
line()

print("Completed: %d/%d" % (done, len(today)))

if len(today):
    print("Completion Rate: %.1f%%" % (100.0 * done / len(today)))

print("Tomorrow Priority:")

alltasks = today + tomorrow
alltasks.sort(key=lambda x: x["score"], reverse=True)

for t in alltasks:
    print(t["name"])

print("Great work! Keep going tomorrow!")