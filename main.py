# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def longest_increasing_streak(list):
    if not list:
        return 0, []

    longest = 1
    streak = [list[0]]
    current_streak = [list[0]]

    for i in range(len(list) - 1):
        if list[i] < list[i + 1]:
            current_streak.append(list[i + 1])
        else:
            if len(current_streak) > longest:
                longest = len(current_streak)
                streak = current_streak.copy() # копируем, а не ссылаемся
            current_streak = [list[i + 1]]

    # проверка последнего стрика
    if len(current_streak) > longest:
        longest = len(current_streak)
        streak = current_streak

    return longest, streak

print(longest_increasing_streak([4,3,2,1]))