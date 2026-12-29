import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime

class TestingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Система проведения тестирования студентов")
        self.root.geometry("760x520")
        self.root.minsize(650, 450)

        # Вопросы хранятся в обычном списке, без базы данных.
        self.questions = [
            {
                "question": "Какой язык используется в этом проекте?",
                "options": ["Java", "Python", "C++", "PHP"],
                "correct": "B"
            },
            {
                "question": "Как обозначается целое число в Python?",
                "options": ["int", "str", "list", "dict"],
                "correct": "A"
            },
            {
                "question": "Какой оператор используется для условия?",
                "options": ["for", "while", "if", "def"],
                "correct": "C"
            },
            {
                "question": "Как создать функцию в Python?",
                "options": ["func", "function", "def", "create"],
                "correct": "C"
            }
        ]

        # Результаты также хранятся в списке до закрытия программы.
        self.results = []
        self.show_main()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def show_main(self):
        self.clear()
        frame = ttk.Frame(self.root, padding=25)
        frame.pack(expand=True)

        ttk.Label(
            frame,
            text="Система проведения\nтестирования студентов",
            font=("Arial", 20, "bold"),
            justify="center"
        ).pack(pady=20)

        ttk.Button(
            frame, text="Пройти тест",
            command=self.start_test, width=38
        ).pack(pady=8)

        ttk.Button(
            frame, text="Управление вопросами (преподаватель)",
            command=self.teacher_panel, width=38
        ).pack(pady=8)

        ttk.Button(
            frame, text="Просмотр результатов",
            command=self.show_results, width=38
        ).pack(pady=8)

        ttk.Label(
            frame,
            text="Вопросы и результаты хранятся в памяти программы.",
            foreground="gray"
        ).pack(pady=18)

    def start_test(self):
        if not self.questions:
            messagebox.showwarning("Нет вопросов", "Сначала добавьте вопросы.")
            return

        name = simpledialog.askstring("Участник", "Введите ФИО студента:")
        if not name or not name.strip():
            return

        self.current_name = name.strip()
        self.answers = []
        self.question_index = 0
        self.show_question()

    def show_question(self):
        self.clear()
        question = self.questions[self.question_index]

        frame = ttk.Frame(self.root, padding=25)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame,
            text=f"Вопрос {self.question_index + 1} из {len(self.questions)}",
            font=("Arial", 12, "bold")
        ).pack(anchor="w", pady=(0, 15))

        ttk.Label(
            frame,
            text=question["question"],
            font=("Arial", 15),
            wraplength=680
        ).pack(anchor="w", pady=10)

        self.answer_var = tk.StringVar(value="")
        for letter, option in zip("ABCD", question["options"]):
            ttk.Radiobutton(
                frame,
                text=f"{letter}. {option}",
                variable=self.answer_var,
                value=letter
            ).pack(anchor="w", pady=7)

        button_text = (
            "Далее" if self.question_index < len(self.questions) - 1
            else "Завершить"
        )
        ttk.Button(
            frame, text=button_text,
            command=self.next_question
        ).pack(pady=25)

    def next_question(self):
        answer = self.answer_var.get()
        if not answer:
            messagebox.showwarning(
                "Ответ не выбран", "Выберите один вариант ответа."
            )
            return

        self.answers.append(answer)
        if self.question_index < len(self.questions) - 1:
            self.question_index += 1
            self.show_question()
        else:
            self.finish_test()

    def finish_test(self):
        score = sum(
            1 for question, answer in zip(self.questions, self.answers)
            if question["correct"] == answer
        )
        total = len(self.questions)
        percent = round(score / total * 100) if total else 0

        self.results.append({
            "name": self.current_name,
            "score": score,
            "total": total,
            "date": datetime.now().strftime("%d.%m.%Y %H:%M")
        })

        messagebox.showinfo(
            "Результат",
            f"Студент: {self.current_name}\n"
            f"Правильных ответов: {score} из {total}\n"
            f"Результат: {percent}%"
        )
        self.show_main()

    def teacher_panel(self):
        self.clear()
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame, text="Управление вопросами",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        form = ttk.Frame(frame)
        form.pack(fill="x", pady=8)

        labels = [
            "Текст вопроса", "Вариант A", "Вариант B",
            "Вариант C", "Вариант D"
        ]
        self.entries = []

        for label in labels:
            row = ttk.Frame(form)
            row.pack(fill="x", pady=3)
            ttk.Label(row, text=label, width=18).pack(side="left")
            entry = ttk.Entry(row)
            entry.pack(side="left", fill="x", expand=True)
            self.entries.append(entry)

        row = ttk.Frame(form)
        row.pack(fill="x", pady=5)
        ttk.Label(row, text="Правильный ответ", width=18).pack(side="left")

        self.correct_var = tk.StringVar(value="A")
        ttk.Combobox(
            row, textvariable=self.correct_var,
            values=["A", "B", "C", "D"],
            state="readonly", width=8
        ).pack(side="left")

        buttons = ttk.Frame(frame)
        buttons.pack(pady=10)

        ttk.Button(
            buttons, text="Добавить вопрос",
            command=self.add_question
        ).pack(side="left", padx=5)

        ttk.Button(
            buttons, text="Удалить выбранный",
            command=self.delete_question
        ).pack(side="left", padx=5)

        self.question_list = tk.Listbox(frame, height=9)
        self.question_list.pack(fill="both", expand=True, pady=8)
        self.refresh_questions()

        ttk.Button(
            frame, text="Назад",
            command=self.show_main
        ).pack(pady=5)

    def refresh_questions(self):
        self.question_list.delete(0, tk.END)
        for number, question in enumerate(self.questions, start=1):
            self.question_list.insert(
                tk.END, f"{number}. {question['question']}"
            )

    def add_question(self):
        values = [entry.get().strip() for entry in self.entries]
        if any(not value for value in values):
            messagebox.showwarning(
                "Заполните поля",
                "Все поля вопроса должны быть заполнены."
            )
            return

        self.questions.append({
            "question": values[0],
            "options": values[1:5],
            "correct": self.correct_var.get()
        })

        for entry in self.entries:
            entry.delete(0, tk.END)

        self.refresh_questions()
        messagebox.showinfo("Готово", "Вопрос добавлен.")

    def delete_question(self):
        selection = self.question_list.curselection()
        if not selection:
            messagebox.showwarning(
                "Выбор", "Выберите вопрос из списка."
            )
            return

        index = selection[0]
        if messagebox.askyesno(
            "Подтверждение", "Удалить выбранный вопрос?"
        ):
            del self.questions[index]
            self.refresh_questions()

    def show_results(self):
        self.clear()
        frame = ttk.Frame(self.root, padding=20)
        frame.pack(fill="both", expand=True)

        ttk.Label(
            frame, text="Результаты тестирования",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        columns = ("name", "score", "date")
        table = ttk.Treeview(frame, columns=columns, show="headings")
        table.heading("name", text="ФИО студента")
        table.heading("score", text="Результат")
        table.heading("date", text="Дата")
        table.column("name", width=300)
        table.column("score", width=120, anchor="center")
        table.column("date", width=180, anchor="center")
        table.pack(fill="both", expand=True)

        for result in reversed(self.results):
            table.insert(
                "", tk.END,
                values=(
                    result["name"],
                    f'{result["score"]}/{result["total"]}',
                    result["date"]
                )
            )

        ttk.Button(
            frame, text="Назад",
            command=self.show_main
        ).pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = TestingApp(root)
    root.mainloop()