import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QLineEdit,
    QCheckBox,
    QComboBox
)

class Window(QWidget):
    def __init__(self):
        super().__init__()

        program_lang = ["Go", "Python", "Java", "C++", "C#", "Javascript"]
        gender = ["Мужской", "Женский"]

        self.setWindowTitle("Регистрация пользователя")
        self.resize(300, 400)

        name_label = QLabel("Имя")
        self.name_line_edit = QLineEdit()

        age_label = QLabel("Возраст")
        self.age_line_edit = QLineEdit()

        self.name_line_edit.setPlaceholderText("Введите имя...")
        self.age_line_edit.setPlaceholderText("Введите возраст...")

        gender_label = QLabel("Пол")
        self.gender_box = QComboBox()
        self.gender_box.addItems(gender)

        program_lang_label = QLabel("Язык программирования")
        self.program_lang_box = QComboBox()
        self.program_lang_box.addItems(program_lang)

        self.experience = QCheckBox("Опыт работы")

        self.save_btn = QPushButton("Сохранить")

        self.save_btn.clicked.connect(self.add_user)

        self.user_info = QLabel("Имя: \nВозраст: \nПол: \nЯзык: \nОпыт: \n")
        self.status = QLabel()

        name_layout = QVBoxLayout()
        name_layout.setSpacing(0)
        name_layout.addWidget(name_label)
        name_layout.addWidget(self.name_line_edit)

        age_layout = QVBoxLayout()
        age_layout.setSpacing(0)
        age_layout.addWidget(age_label)
        age_layout.addWidget(self.age_line_edit)

        name_age_layout = QHBoxLayout()
        name_age_layout.addLayout(name_layout)
        name_age_layout.addLayout(age_layout)

        gender_layout = QVBoxLayout()
        gender_layout.setSpacing(0)
        gender_layout.addWidget(gender_label)
        gender_layout.addWidget(self.gender_box)

        program_lang_layout = QVBoxLayout()
        program_lang_layout.setSpacing(0)
        program_lang_layout.addWidget(program_lang_label)
        program_lang_layout.addWidget(self.program_lang_box)

        layout = QVBoxLayout()
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(20)
        layout.addLayout(name_age_layout)
        layout.addLayout(gender_layout)
        layout.addLayout(program_lang_layout)
        layout.addWidget(self.experience)
        layout.addWidget(self.save_btn)
        layout.addWidget(self.user_info)
        layout.addWidget(self.status)
        self.setLayout(layout)

    def add_user(self):
        name = self.name_line_edit.text()
        age = self.age_line_edit.text()
        gender = self.gender_box.currentText()
        program_lang = self.program_lang_box.currentText()
        experience = ""

        if self.experience.isChecked():
            experience = "Да"
        else:
            experience = "Нет"

        if name and age and gender and program_lang:
            self.user_info.setText(f"Имя:  {name}\nВозраст:  {age}\nПол:  {gender}\nЯзык:  {program_lang}\nОпыт:  {experience}\n")
            self.status.setStyleSheet("color: green")
            self.status.setText("Пользователь сохранён!")
        else:
            self.user_info.setText(f"Имя: \nВозраст: \nПол: \nЯзык: \nОпыт: \n")
            self.status.setStyleSheet("color: red")
            self.status.setText("Введите все данные!")

app = QApplication(sys.argv)
window = Window()
window.show()
sys.exit(app.exec())
