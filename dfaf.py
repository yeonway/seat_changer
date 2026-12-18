import tkinter as tk
import random

# 학생 이름 리스트 (25명)
students = ["학생01", "학생02", "학생03", "학생04", "학생05", "학생06", "학생07", "학생08",
"학생09", "학생10", "학생11", "학생12", "학생13", "학생14", "학생15", "학생16",
"학생17", "학생18", "학생19", "학생20", "학생21", "학생22", "학생23", "학생24",
"학생25"]

# 학생들을 랜덤하게 섞기
random.shuffle(students)

# GUI 창 생성
root = tk.Tk()
root.title("자리 배치 (25명)")

# 창 크기
w, h = 540, 350

# 화면 크기 가져오기
sw = root.winfo_screenwidth()
sh = root.winfo_screenheight()

# 중앙 위치 계산
x = (sw - w) // 2
y = (sh - h) // 2

# 위치 지정
root.geometry(f"{w}x{h}+{x}+{y}")

def create_seats():
    student_index = 0
    
    # 자리 배치: 2인 책상 × 12개 + 1인 책상 × 1개 = 25명
    for row in range(5):
        for col in range(3):  # 3개의 책상 열
            # 마지막 줄(4행) 첫 번째 열(0열)은 1인 책상
            if row == 4 and col == 0:
                # 1인 책상
                if student_index < len(students):
                    name = students[student_index]
                    label = tk.Label(root, text=name, width=8, height=2, 
                                   relief="solid", font=("Arial", 10, "bold"), bg="lightgreen")
                    label.grid(row=row, column=col*3, columnspan=2, padx=(10,30), pady=5)
                    student_index += 1
            else:
                # 2인 책상 (왼쪽 학생)
                if student_index < len(students):
                    name1 = students[student_index]
                    label1 = tk.Label(root, text=name1, width=8, height=2, 
                                    relief="solid", font=("Arial", 10, "bold"), bg="lightblue")
                    label1.grid(row=row, column=col*3, padx=(10,2), pady=5)
                    student_index += 1
                
                # 2인 책상 (오른쪽 학생)
                if student_index < len(students):
                    name2 = students[student_index]
                    label2 = tk.Label(root, text=name2, width=8, height=2, 
                                    relief="solid", font=("Arial", 10, "bold"), bg="lightblue")
                    label2.grid(row=row, column=col*3+1, padx=(2,30), pady=5)
                    student_index += 1

# 다시 섞기 버튼
def reshuffle():
    random.shuffle(students)
    # 기존 학생 라벨들 제거
    for widget in root.winfo_children():
        if isinstance(widget, tk.Label) and widget not in [info_label]:
            text = widget.cget('text')
            if text not in ['다시 섞기', '총 25명 | 파란색: 2인 책상, 초록색: 1인 책상']:
                widget.destroy()
    
    create_seats()




# 초기 자리 배치
create_seats()

shuffle_btn = tk.Button(root, text="다시 섞기", command=reshuffle, 
                       font=("Arial", 12, "bold"), bg="orange", fg="white")
shuffle_btn.grid(row=6, column=4, pady=15)

# 정보 라벨
info_label = tk.Label(root, text="총 25명 | 파란색: 2인 책상, 초록색: 1인 책상", 
                     font=("Arial", 9, "bold"), fg="gray")
info_label.grid(row=7, column=0, columnspan=9, pady=5)

root.mainloop()
