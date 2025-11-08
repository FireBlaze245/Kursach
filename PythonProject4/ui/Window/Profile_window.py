from PyQt6.QtCore import Qt, pyqtSignal

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QGridLayout, QFrame
from sqlalchemy import select

from db_DIC.auth_service import AppState
from db_DIC.db_session import get_db_session
from db_DIC.models import *
from ui.Templaet_main import CollapsibleNavBar


class ProfileWindow(QWidget):
    changepaswd=pyqtSignal()
    def __init__(self, user):

        super().__init__()
        self.user = user

        if user.role =="admin" or user.role =="employee":
            with get_db_session() as session:
                stmt = select(Employees).where(Employees.Employee_Login == self.user.login)
                result = session.execute(stmt)
                employees = result.scalars().all()

                for emp in employees:
                    self.userObj=([
                        emp.ID_employee,
                        emp.Employee_Login,
                        emp.Password,
                        emp.Surname,
                        emp.Name,
                        emp.Patronymic,
                        emp.Number_phone,
                        emp.Post_ID]
                    )
                print((self.userObj))

                #self.userObj = session.scalar(stmt).
            self.bool_check=True
            # print("GOOOOOOD")
        else:
            # print("NOOOOOOOOOOO")
            self.bool_check = False
        self.init_ui()

    def init_ui(self):

        # Создание основного layout (горизонтального)
        self.main_layout = QVBoxLayout(self)
        # Убираем отступы вокруг layout
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        # Убираем расстояние между виджетами
        self.main_layout.setSpacing(0)

        # Заголовок контента
        self.content_title = QLabel("Магазин электроники 'PapiRus'")
        self.content_title.setStyleSheet("""
                                    QLabel {
                                        background-color: qlineargradient(x1: 0, y1: 1, x2: 1, y2: 0, stop: 0 #4B4D86, stop: 1 #8F93FF);
                                        color: #9AFF9A;
                                        font-weight: bold;
                                        font-size: 32px;
                                        padding: 10px;
                                    }
                                """)
        # Выравнивание по центру
        self.content_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.main_layout.addWidget(self.content_title)

        # Создание контентной области
        self.content_frame = QFrame()
        self.content_frame.setStyleSheet("""
                            QFrame {
                                background-color: #f5f5f5;
                                border: none;
                            }
                        """)

        # Вертикальный layout для контентной области
        content_layout = QHBoxLayout(self.content_frame)
        # Устанавливаем отступы
        content_layout.setContentsMargins(0, 0, 0, 0)

        # Создание и добавление панели навигации
        self.nav_frame = CollapsibleNavBar(self)
        content_layout.addWidget(self.nav_frame)

        self.content_widget = QWidget()
        self.info_layout=QVBoxLayout(self.content_widget)
        self.info_layout.setContentsMargins(5, 0, 0, 0)
        label_name = QLabel(" Ваш логин:")
        label_name.setStyleSheet("""
                                QLabel {
                                    font-size: 15px;
                                }
                            """)
        login_name = QLineEdit(self.user.login)
        login_name.setReadOnly(True)
        login_name.setFixedSize(130, 30)

        #layout_password = QVBoxLayout(widget)
        label_password = QLabel(" Ваш пароль:")
        label_password.setStyleSheet("""
                                        QLabel {
                                            font-size: 15px;
                                        }
                                    """)
        self.password_widget=QWidget()
        layout_edit_password = QHBoxLayout(self.password_widget)
        layout_edit_password.setContentsMargins(0, 0, 0, 0)
        self.password_label = QLineEdit(self.user.password)
        self.password_label.setFixedSize(130, 30)
        self.password_label.setReadOnly(True)
        non_label = QLabel("")
        non_label.setFixedSize(120, 30)
        self.renew_password = QPushButton("Изменить")
        self.renew_password.clicked.connect(self.changepaswd)
        self.renew_password.setFixedSize(80, 30)
        layout_edit_password.addWidget(self.password_label)
        layout_edit_password.addWidget(non_label)
        layout_edit_password.addWidget(self.renew_password)
        layout_edit_password.addStretch()

        self.content_grid = QWidget()
        self.layout_list = QGridLayout(self.content_grid)
        self.layout_list.setContentsMargins(0, 0, 0, 0)

        self.row=1
        self.col=0
        spispok_col = [" Фамилия: ", " Имя: ", " Отчество", " Номер телефона: "]
        for i in range(4):
            self.surname_label = QLabel(spispok_col[i])
            self.surname_label.setStyleSheet("""
                                            QLabel {
                                                font-size: 15px;
                                            }
                                        """)
            self.surname_label.setFixedSize(150, 30)
            self.surname_label.setVisible(self.bool_check)

            try:
                self.surname_edit=QLineEdit(str(self.userObj[3+i]))
            except:
                self.surname_edit=QLineEdit("")
            self.surname_edit.setStyleSheet("""
                                            QLabel {
                                                font-size: 15px;
                                            }
                                        """)
            self.surname_edit.setFixedSize(150, 30)
            self.surname_edit.setReadOnly(True)
            self.surname_edit.setVisible(self.bool_check)

            self.layout_list.addWidget(self.surname_label, 0, self.col)
            self.layout_list.addWidget(self.surname_edit, 1, self.col)


            self.col += 1

        label=QLabel(" ")
        self.layout_list.addWidget(label,0,4,2,2)
        self.layout_list.columnStretch(4)
        self.content_grid.setVisible(self.bool_check)
        #self.layout_list.addWidget(self.surname_edit, 1, self.col)


        self.info_layout.addWidget(label_name)
        self.info_layout.addWidget(login_name)

        self.info_layout.addWidget(label_password)
        self.info_layout.addWidget(self.password_widget)

        self.info_layout.addWidget(self.content_grid)

        self.info_layout.addStretch()
        content_layout.addWidget(self.content_widget)

        self.main_layout.addWidget(self.content_frame)

        # Устанавливаем layout на content_widget
        self.setLayout(self.main_layout)

    def update_passw(self):
        self.hide()
        self.password_label.setText(AppState.currentUser.password)
        self.show()






