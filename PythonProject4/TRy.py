from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox
import sys


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # Создаём QComboBox
        self.combo = QComboBox()

        # Добавляем элементы
        self.combo.addItem("Яблоко")
        self.combo.addItem("Банан")
        self.combo.addItems(["Вишня", "Груша"])

        # Включаем режим редактирования
        self.combo.setEditable(True)

        # Подключаем обработчики сигналов
        self.combo.currentIndexChanged.connect(self.on_index_changed)
        self.combo.currentTextChanged.connect(self.on_text_changed)

        # Размещаем виджет
        layout = QVBoxLayout()
        layout.addWidget(self.combo)
        self.setLayout(layout)

    def on_index_changed(self, index):
        print(f"Выбран индекс: {index}")

    def on_text_changed(self, text):
        print(f"Изменён текст: {text}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
