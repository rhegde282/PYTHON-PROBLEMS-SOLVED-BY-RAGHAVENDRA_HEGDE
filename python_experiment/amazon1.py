import math
def manageServerLogs(serverLogs):
    minute_count = {}

    for log in serverLogs:
        time = log.split(']')[0][1:]  # extract time

        if time not in minute_count:
            minute_count[time] = 0

        minute_count[time] += 1

    days = 1

    for count in minute_count.values():
        needed = math.ceil(count / 10)
        days = max(days, needed)

    return days


serverLogs = [
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request",
"[05:00 a.m.]: Request"
]

days = manageServerLogs(serverLogs)
print(days)