from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox

from db_DIC.auth_service import authorize_user


class LoginWindow(QWidget):
    switchToMain = pyqtSignal()
    switchToRegister=pyqtSignal()
    def __init__(self):
        super().__init__()

        self.initUI()

    def clearer_login(self):
        self.login_edit.clear()
        self.password_edit.clear()


    def initUI(self):


        layout_edit = QVBoxLayout()
        layout = QVBoxLayout()

        self.login_label = QLabel('Логин:')
        self.login_label.setStyleSheet("""
                            QLabel {
                                font-size: 15px;
                            }
                        """)
        self.login_label.setFixedSize(180, 30)
        self.login_edit = QLineEdit()
        self.login_edit.setFixedSize(180, 30)
        self.password_label = QLabel('Пароль:')
        self.password_label.setStyleSheet("""
                            QLabel {
                                font-size: 15px;
                            }
                        """)
        self.password_label.setFixedSize(180, 30)
        self.password_edit = QLineEdit()
        self.password_edit.setFixedSize(180, 30)
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)

        label_name = QLabel("Магазин электроники 'PapiRus'")
        label_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_name.setFixedSize(280, 60)
        label_name.setStyleSheet("""
                            QLabel {
                                background-color: qlineargradient(x1: 0, y1: 1, x2: 1, y2: 0, stop: 0 #4B4D86, stop: 1 #8F93FF);
                                color: #9AFF9A; 
                                font-size: 17px;
                            }
                        """)



        layout_edit.addWidget(self.login_label)
        layout_edit.addWidget(self.login_edit)
        layout_edit.addWidget(self.password_label)
        layout_edit.addWidget(self.password_edit)

        layout_edit.setContentsMargins(20, 0, 0, 0)
        layout_edit.setSpacing(0)

        layout.addWidget(label_name)
        layout.addLayout(layout_edit)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.login_btn = QPushButton('Войти')
        self.login_btn.clicked.connect(self.handle_switch_to_main)
        self.register_btn = QPushButton('Зарегистрироваться')
        self.register_btn.clicked.connect(self.handle_switch_to_register)

        layout_button = QVBoxLayout()
        layout_button.addWidget(self.login_btn)
        layout_button.addWidget(self.register_btn)
        layout_button.setContentsMargins(60, 0, 60, 0)
        layout_button.setSpacing(10)

        layout.addStretch()
        layout.addLayout(layout_button)
        layout.addStretch()

        self.setLayout(layout)

    def handle_switch_to_register(self):
        self.clearer_login()
        self.switchToRegister.emit()

    def handle_switch_to_main(self) -> None:
        login = self.login_edit.text()
        password = self.password_edit.text()
        if len(login) == 0 or len(password) == 0:
            QMessageBox.warning(self, 'Ошибка', 'Все поля должны быть заполнены')
            return None
        result = authorize_user(login, password)
        if result=='Авторизация прошла успешно':
            self.clearer_login()
            self.switchToMain.emit()
            return None
        QMessageBox.warning(self, 'Ошибка', result)