import sys
from PyQt6.QtWidgets import QApplication, QWidget, QLineEdit, QComboBox, QPushButton, QMessageBox, QTableWidget, QTableWidgetItem, QVBoxLayout


class Info:
    def __init__(self):
        self._items = []

    def add(self, title, type, rating):
        self._items.append({"title": title, "type": type, "rating": rating})

    def get_all(self):
        return self._items
    
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.info = Info()
        self.setWindowTitle("Дз №5")
        self.resize(500, 400)
        self.init_ui()

    def init_ui(self):
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Название", "Жанр", "Рейтинг"])

        self.line = QLineEdit()
        self.line.setPlaceholderText("Введите название игры")

        self.box = QComboBox()
        self.box.addItems(["Песочница", "Шутер", "Экшен", "Хоррор", "Стратегии", "Ролевые"])

        self.combo = QComboBox()
        self.combo.addItems(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10"])

        self.button = QPushButton("Добавить")
        self.button.clicked.connect(self.on_button)

        layout = QVBoxLayout()
        layout.addWidget(self.table)
        layout.addWidget(self.line)
        layout.addWidget(self.box)
        layout.addWidget(self.combo)
        layout.addWidget(self.button)
        self.setLayout(layout)

    def ret(self):
        data = self.info.get_all()
        self.table.setRowCount(len(data))

        for row, item in enumerate(data):
            self.table.setItem(row, 0, QTableWidgetItem(item["title"]))
            self.table.setItem(row, 1, QTableWidgetItem(item["type"]))
            self.table.setItem(row, 2, QTableWidgetItem(item["rating"]))

    def on_button(self):
        title = self.line.text().strip()
        type = self.box.currentText()
        rating = self.combo.currentText()

        if not title:
            QMessageBox.critical(self, "Ошибка", "Введите имя")
            return
        
        self.info.add(title, type, rating)
        self.ret()

        self.line.clear()


app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())



