import sys
from PyQt6.QtWidgets import  QApplication,QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,QLabel,QLineEdit,QTextEdit,QPushButton,QListWidget,QMessageBox,QComboBox
from PyQt6.QtCore import pyqtSignal
class TaskManager(QMainWindow):
    task_created = pyqtSignal(str)
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Task Manager 2.0")
        self.resize(600, 550)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        title_label = QLabel("Task Manager 2.0")
        title_label.setObjectName("title")
        main_layout.addWidget(title_label)

        main_layout.addWidget(QLabel("Название задачи:"))

        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Введите название задачи...")
        main_layout.addWidget(self.task_input)

        self.char_label = QLabel("Название: 0 символов")
        main_layout.addWidget(self.char_label)
        main_layout.addWidget(QLabel("Описание задачи:"))

        self.description_input = QTextEdit()
        self.description_input.setPlaceholderText("Введите описание...")
        main_layout.addWidget(self.description_input)

        # Часть дз (приоритет)
        main_layout.addWidget(QLabel("Приоритет:"))
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["Low", "Medium", "High"])
        main_layout.addWidget(self.priority_combo)

        self.add_button = QPushButton("Добавить задачу")
        main_layout.addWidget(self.add_button)

        main_layout.addWidget(QLabel("Список задач:"))

        self.task_list = QListWidget()
        main_layout.addWidget(self.task_list)

        self.status_label = QLabel("Задач: 0")
        main_layout.addWidget(self.status_label)

        self.clear_button = QPushButton("Очистить список")
        main_layout.addWidget(self.clear_button)

        # Часть дз (удаление)
        self.delete_button = QPushButton("Удалить выбранную задачу")
        self.delete_button.setEnabled(False)
        main_layout.addWidget(self.delete_button)

        self.add_button.clicked.connect(self.add_task)
        self.clear_button.clicked.connect(self.clear_tasks)
        self.delete_button.clicked.connect(self.delete_task)
        self.task_input.textChanged.connect(self.update_char_count)
        # Часть дз (следим за выбором задачи)
        self.task_list.itemSelectionChanged.connect(
            self.update_delete_button_state
        )
        # Часть дз (подключаем собственный сигнал)
        self.task_created.connect(self.update_status_after_creation)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f3f4f6;
            }

            QLabel {
                color: #333333;
                font-size: 14px;
            }

            QLabel#title {
                font-size: 24px;
                font-weight: bold;
                color: #263b63;
                padding: 8px;
            }

            QLineEdit, QTextEdit {
                background-color: white;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 8px;
                font-size: 14px;
                color: black;
            }

            QLineEdit:focus, QTextEdit:focus {
                border: 2px solid #4776c7;
            }

            QPushButton {
                background-color: #4776c7;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #345fa8;
            }

            QPushButton:pressed {
                background-color: #24477f;
            }

            QPushButton:disabled {
                background-color: #aab4c3;
                color: #eeeeee;
            }

            QListWidget {
                background-color: white;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 5px;
                font-size: 14px;
            }

            QListWidget::item {
                padding: 8px;
                border-bottom: 1px solid #eeeeee;
            }

            QListWidget::item:selected {
                background-color: #dce8fa;
                color: #263b63;
            }
            
            QComboBox {
                background-color: white;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding: 8px;
                font-size: 14px;
            }
        """)

    def add_task(self):
        title = self.task_input.text().strip()
        description = self.description_input.toPlainText().strip()

        if not title:
            QMessageBox.warning(
                self,
                "Предупреждение",
                "Введите название задачи!"
            )
            return

        # часть дз (получаем выбранный приоритет)
        priority = self.priority_combo.currentText()

        # Часть дз (формируем текст задачи)
        task_text = f"[{priority}] {title}"

        if description:
            task_text = f"{title} — {description}"


        self.task_list.addItem(task_text)
        self.task_input.clear()
        self.description_input.clear()
        self.priority_combo.setCurrentIndex(0)
        self.task_created.emit(title)

    def update_char_count(self, text):
        self.char_label.setText(
            f"Название: {len(text)} символов"
        )

    def update_status_after_creation(self, title):
        count = self.task_list.count()

        self.status_label.setText(
            f"Задач: {count}. Последняя добавленная: {title}"
        )
    # Часть дз
    def update_delete_button_state(self):
        selected_item = self.task_list.currentItem()

        self.delete_button.setEnabled(
            selected_item is not None
        )

    def delete_task(self):
        selected_row = self.task_list.currentRow()

        if selected_row == -1:
            return

        answer = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы действительно хотите удалить выбранную задачу?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.takeItem(selected_row)
            self.update_task_count()

    def clear_tasks(self):
        if self.task_list.count() == 0:
            QMessageBox.information(
                self,
                "Информация",
                "Список задач уже пуст."
            )
            return

        answer = QMessageBox.question(
            self,
            "Подтверждение",
            "Вы действительно хотите удалить все задачи?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )

        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.update_task_count()

app = QApplication(sys.argv)
window = TaskManager()
window.show()
sys.exit(app.exec())