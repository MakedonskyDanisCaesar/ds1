import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QTextEdit
)


class StudentApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Database")
        self.setGeometry(100, 100, 400, 400)

        self.init_ui()
        self.init_db()

    def init_ui(self):
        # Поля ввода
        self.name_input = QLineEdit()
        self.age_input = QLineEdit()
        self.grade_input = QLineEdit()

        # Метки
        name_label = QLabel("Name:")
        age_label = QLabel("Age:")
        grade_label = QLabel("Grade:")

        # Кнопки
        self.add_button = QPushButton("Добавить")
        self.show_button = QPushButton("Показать всех")

        # Область вывода
        self.output = QTextEdit()
        self.output.setReadOnly(True)

        # Компоновка
        layout = QVBoxLayout()

        input_layout = QVBoxLayout()
        input_layout.addWidget(name_label)
        input_layout.addWidget(self.name_input)
        input_layout.addWidget(age_label)
        input_layout.addWidget(self.age_input)
        input_layout.addWidget(grade_label)
        input_layout.addWidget(self.grade_input)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.show_button)

        layout.addLayout(input_layout)
        layout.addLayout(button_layout)
        layout.addWidget(self.output)

        self.setLayout(layout)

        # Подключение кнопок к методам
        self.add_button.clicked.connect(self.add_student)
        self.show_button.clicked.connect(self.show_students)

    def init_db(self):
        """Создаёт базу данных и таблицу, если они не существуют."""
        conn = self.connect_db()
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                grade TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def connect_db(self):
        """Подключается к базе данных."""
        return sqlite3.connect("students.db")

    def add_student(self):
        """Добавляет запись в базу данных."""
        name = self.name_input.text().strip()
        age = self.age_input.text().strip()
        grade = self.grade_input.text().strip()

        if not name or not age or not grade:
            self.output.setText("Пожалуйста, заполните все поля.")
            return

        try:
            age = int(age)
        except ValueError:
            self.output.setText("Возраст должен быть числом.")
            return

        conn = self.connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
        conn.commit()
        conn.close()

        self.output.setText(f"Студент {name} добавлен.")
        self.name_input.clear()
        self.age_input.clear()
        self.grade_input.clear()

    def show_students(self):
        """Выводит всех студентов из базы данных."""
        conn = self.connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()
        conn.close()

        if not rows:
            self.output.setText("Нет записей в базе данных.")
        else:
            text = "\n".join([f"{id}. {name}, Age: {age}, Grade: {grade}" for id, name, age, grade in rows])
            self.output.setText(text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StudentApp()
    window.show()
    sys.exit(app.exec())
