def func_sort_mark(scores_parm):
    marks_sorted = sorted(scores_parm.items(),key=lambda x:x[1],reverse=True)
    if marks_sorted[i][1] > marks_sorted[i+1][1]
        return marks_sorted[i+1][1]
    else:
        for i in range(len(marks_sorted)-1):
           if marks_sorted[i][1] == marks_sorted[i+1][1]:
              second_heighest = marks_sorted[i+1][1]
        return second_heighest




scores = {
    "Ravi": 85,
    "Priya": 95,
    "Amit": 70,
    "Kiran": 90,
    "Arun": 80
}
score_sort = func_sort_mark(scores)