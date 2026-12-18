import tkinter as tk
import random

students = ["학생01", "학생02", "학생03", "학생04", "학생05", "학생06", "학생07", "학생08",
"학생09", "학생10", "학생11", "학생12", "학생13", "학생14", "학생15", "학생16",
"학생17", "학생18", "학생19", "학생20", "학생21", "학생22", "학생23", "학생24",
"학생25"]

result = {}

random.shuffle(students)

for i, name in enumerate(students, 1):
    result[i] = name




root = tk.Tk()
root.title("자리 배치")

index = 0

for row in range(6):
    for col in range(3):
        # 마지막 줄의 [5,0]은 비워둠
        if row == 5 and col == 0:
            spacer = tk.Label(root, text="", width=10, height=2)
            spacer.grid(row=row, column=col, padx=5, pady=5)
            continue

        이름 = 학생들[index]
        label = tk.Label(root, text=이름, width=10, height=2, relief="solid", font=("Arial", 12))
        label.grid(row=row, column=col, padx=5, pady=5)
        index += 1

root.mainloop()