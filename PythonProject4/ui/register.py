from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox

from db_DIC.auth_service import register_user


class RegisterWindow(QWidget):
    switchToLogin = pyqtSignal()
    switchToMain = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.initUI()

        """def clearer_reg(self):
        self.login_edit.clear()
        self.password_edit.clear()
        self.confirm_edit.clear()"""


    def clearer_reg(self):
        self.login_edit.clear()
        self.password_edit.clear()
        self.confirm_edit.clear()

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

        self.confirm_label = QLabel('Подтверждение:')
        self.confirm_label.setStyleSheet("""
                                            QLabel {
                                                font-size: 15px;
                                            }
                                        """)
        self.confirm_label.setFixedSize(180, 30)
        self.confirm_edit = QLineEdit()
        self.confirm_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.confirm_edit.setFixedSize(180, 30)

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
        layout_edit.addWidget(self.confirm_label)
        layout_edit.addWidget(self.confirm_edit)
        layout_edit.setContentsMargins(20, 0, 0, 0)
        layout_edit.setSpacing(0)

        layout.addWidget(label_name)
        layout.addLayout(layout_edit)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)


        register_btn = QPushButton('Зарегистрироваться')
        register_btn.clicked.connect(self.handle_switch_to_main)
        back_btn = QPushButton('Назад')
        back_btn.clicked.connect(self.handle_switch_to_login)

        layout_button = QVBoxLayout()
        layout_button.addWidget(register_btn)
        layout_button.addWidget(back_btn)
        layout_button.setContentsMargins(60, 0, 60, 0)
        layout_button.setSpacing(10)

        layout.addStretch()
        layout.addLayout(layout_button)
        layout.addStretch()

        self.setLayout(layout)
        """Переходы между окнами"""

    def handle_switch_to_login(self):
        self.clearer_reg()
        self.switchToLogin.emit()

    def handle_switch_to_main(self) -> None:
        login = self.login_edit.text()
        password = self.password_edit.text()
        confirmPassword = self.confirm_edit.text()

        # Проверка на пустые поля
        if len(login) == 0 or len(password) == 0 or len(confirmPassword) == 0:
            QMessageBox.warning(self, 'Ошибка', 'Все поля должны быть заполнены')
            return None

        # Проврка количества символов в логине
        if len(login) < 4 or len(login) > 100:
            QMessageBox.warning(self, 'Ошибка', 'Логин должен содержать от 4 до 100 символов')
            return None

        # Проверка количества символов пароля
        if len(password) < 4:
            QMessageBox.warning(self, 'Ошибка', 'Пароль должен содержать больше 4 символов')
            return None

        # Проверка соответствия пароля и подтверждения пароля
        if not password == confirmPassword:
            QMessageBox.warning(self, 'Ошибка', 'Пароль и подтверждение пароля должны совпадать')
            return None

        # Попытка регистрации с обращением к бд
        result = register_user( login, password)

        # Проверка с обращением к бд
        if result=='Введенный логин уже существует':
            QMessageBox.warning(self, 'Ошибка', result)
            return None

        # Если регистрация успешна
        if result=='Регистрация прошла успешно':
            self.clearer_reg()
            self.switchToMain.emit()






