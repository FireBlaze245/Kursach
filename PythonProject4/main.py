import sys
from PyQt6.QtWidgets import QApplication, QStackedWidget, QGridLayout, QHBoxLayout, QComboBox

from db_DIC.auth_service import *
from ui.Window.Main_window import MainWindow
from ui.Window.Search_window import SearchWindow
from ui.Window.Profile_window import ProfileWindow
from ui.Window.YourOrder_Window import YourOrdersWindow
from ui.Window.Orders_window import OrdersWindow
from ui.Window.Employees_window import EmployeesWindow
from ui.login import *
from ui.register import *


class FirstWindowManager(QStackedWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Авторизация')
        self.setFixedSize(280, 360)

        self.loginWindow = LoginWindow()
        self.registerWindow = RegisterWindow()

        self.addWidget(self.loginWindow)
        self.addWidget(self.registerWindow)

        self.loginWindow.switchToRegister.connect(self.show_register)
        self.registerWindow.switchToLogin.connect(self.show_login)
        self.loginWindow.switchToMain.connect(self.show_main)
        self.registerWindow.switchToMain.connect(self.show_main)

        self.show_login()

    def show_login(self):
        self.setWindowTitle('Авторизация')

        self.setCurrentWidget(self.loginWindow)

    def show_register(self):
        self.setWindowTitle('Регистрация')
        self.setCurrentWidget(self.registerWindow)

    def show_main(self):
        self.hide()
        mainWindowManager.init_main_app(AppState.currentUser)
        mainWindowManager.show()



class SecondWindowManager(QStackedWidget):
    profilewindow = None
    def __init__(self):
        super().__init__()
        self.employeeswindow = None
        self.orderswindow = None
        self.yourorderswindow = None
        self.searchwindow = None
        self.mainwindow = None

    def init_main_app(self, user):
        # Title - это заголовок программы, как мы ранее изучали
        self.setWindowTitle("Магазин электроники 'PapiRus'")
        # Геометрия - это навигация положения и размеров окна (x, y, width, height)
        self.setMinimumSize(990, 510)

        self.mainwindow = MainWindow(user)
        self.searchwindow = SearchWindow(user)
        self.profilewindow = ProfileWindow(user)
        self.yourorderswindow = YourOrdersWindow(user)
        self.orderswindow = OrdersWindow(user)
        self.employeeswindow = EmployeesWindow(user)

        self.profilewindow.changepaswd.connect(self.show_new_password)

        self.employeeswindow.search_employee.connect(self.show_search_emp)
        self.employeeswindow.add_employee.connect(self.show_add_emp)
        self.employeeswindow.sub_employee.connect(self.show_sub_emp)


        self.pages= [self.mainwindow, self.searchwindow, self.profilewindow, self.yourorderswindow, self.orderswindow,
                self.employeeswindow]
        for i in range(len(self.pages)):

            self.pages[i].nav_frame.switchToMainPage.connect(self.switch_to_main)
            self.pages[i].nav_frame.switchToSearch.connect(self.switch_to_search)
            self.pages[i].nav_frame.switchToProfile.connect(self.switch_to_profile)
            self.pages[i].nav_frame.switchToYourOrders.connect(self.switch_to_yourorders)
            self.pages[i].nav_frame.switchToOrders.connect(self.switch_to_orders)
            self.pages[i].nav_frame.switchToEmployees.connect(self.switch_to_employees)

        self.addWidget(self.mainwindow)
        self.addWidget(self.searchwindow)
        self.addWidget(self.profilewindow)
        self.addWidget(self.yourorderswindow)
        self.addWidget(self.orderswindow)
        self.addWidget(self.employeeswindow)

        self.setCurrentWidget(self.mainwindow)

    def switch_to_main(self):
        self.setCurrentWidget(self.mainwindow)

    def switch_to_search(self):
        self.setCurrentWidget(self.searchwindow)

    def switch_to_profile(self):
        self.setCurrentWidget(self.profilewindow)

    def switch_to_yourorders(self):
        self.setCurrentWidget(self.yourorderswindow)

    def switch_to_orders(self):
        self.setCurrentWidget(self.orderswindow)

    def switch_to_employees(self):
        self.setCurrentWidget(self.employeeswindow)

    def show_new_password(self):

        self.password_window = ChangePassword()
        self.password_window.show()
    def show_search_emp(self):
        with get_db_session() as session:
            stmt = select(Employees).where(Employees.Employee_Login == self.employeeswindow.return_line())
            loginExists = session.scalar(stmt)
            if len(self.employeeswindow.return_line())<= 0:
                QMessageBox.warning(self,"Ошибка", "Поле не заполнено")
                return
            else:
                if loginExists:
                    self.search_emp_window=SearchEmpWindow(self.employeeswindow.return_line())
                    self.search_emp_window.show()
                else:
                    QMessageBox.warning(self.employeeswindow, "Ошибка","Неверно введён login!")

    def show_add_emp(self):
        self.add_emp_window=AddEmpWindow(self.employeeswindow.last_id_def())
        self.add_emp_window.show()

    def show_sub_emp(self):
        self.sub_emp_window=SubEmpWindow()
        self.sub_emp_window.show()

class ChangePassword(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def clearer_login(self):
        self.new_password_edit.clear()
        self.new_confirm.clear()

    def initUI(self):
        self.setWindowTitle('Новый пароль')
        self.setFixedSize(280, 280)

        layout = QVBoxLayout()
        layout_edit = QVBoxLayout()

        self.password_label = QLabel('Новый пароль:')
        self.password_label.setStyleSheet("""
                            QLabel {
                                font-size: 15px;
                            }
                        """)
        self.password_label.setFixedSize(180, 30)
        self.new_password_edit = QLineEdit()
        self.new_password_edit.setFixedSize(180, 30)
        self.new_password_label = QLabel('Повторите пароль:')
        self.new_password_label.setStyleSheet("""
                            QLabel {
                                font-size: 15px;
                            }
                        """)
        self.new_password_label.setFixedSize(180, 30)
        self.new_confirm = QLineEdit()
        self.new_confirm.setFixedSize(180, 30)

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



        layout_edit.addWidget(self.password_label)
        layout_edit.addWidget(self.new_password_edit)
        layout_edit.addWidget(self.new_password_label)
        layout_edit.addWidget(self.new_confirm)

        layout_edit.setContentsMargins(20, 0, 0, 0)
        layout_edit.setSpacing(0)

        layout.addWidget(label_name)
        layout.addLayout(layout_edit)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.Save_password = QPushButton('Сохранить')
        self.Save_password.clicked.connect(self.chekPassword)

        layout_button = QVBoxLayout()
        layout_button.addWidget(self.Save_password)
        layout_button.setContentsMargins(60, 0, 60, 0)
        layout_button.setSpacing(10)

        layout.addLayout(layout_button)

        self.setLayout(layout)

    def chekPassword(self):
        if self.new_password_edit.text() != self.new_confirm.text():
            self.clearer_login()
            QMessageBox.warning(self, "Ошибка", "Пароли не совпадают")
        else:
            self.handle_new_password()



    def handle_new_password(self):
        #from main import SecondWindowManager
        from sqlalchemy import update
        try:
            with get_db_session() as session:
                if AppState.currentUser.role=="User":
                    stmt = (update(Users).where(Users.Login_user == AppState.currentUser.login).values(Password=self.new_password_edit.text()))
                    result = session.execute(stmt)
                    session.commit()
                else:
                    stmt = (update(Employees).where(Employees.Employee_Login == AppState.currentUser.login).values(Password=self.new_password_edit.text()))
                    result = session.execute(stmt)
                    session.commit()

                if result.rowcount>0:
                    QMessageBox.information(self,"Информация", "Пароль был изменён!")
                    authorize_user(AppState.currentUser.login, self.new_password_edit.text())
                    mainWindowManager.profilewindow.update_passw()
                    self.hide()

                else:
                    QMessageBox.warning(self, 'Ошибка', 'Изменений нет!')
        except Exception as e:
            #Откатываем изменения при ошибке
            session.rollback()
            print(f"Произошла ошибка при обновлении: {str(e)}")

class SearchEmpWindow(QWidget):
    def __init__(self, login):
        super().__init__()
        self.setWindowTitle('Поиск сотрудника')
        self.setFixedSize(770, 200)

        layout = QVBoxLayout()

        label_name = QLabel("Магазин электроники 'PapiRus'")
        label_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_name.setFixedSize(770, 60)
        label_name.setStyleSheet("""
                                        QLabel {
                                            background-color: qlineargradient(x1: 0, y1: 1, x2: 1, y2: 0, stop: 0 #4B4D86, stop: 1 #8F93FF);
                                            color: #9AFF9A; 
                                            font-size: 17px;
                                        }
                                    """)
        ## ВЫВОД СОТРУДНИКА ПО ЛОГИНУ
        layout_edit = QGridLayout()
        with get_db_session() as session:
            stmt = select(Employees).where(Employees.Employee_Login == login)
            result = session.execute(stmt)
            employees = result.scalars().all()

            for emp in employees:
                self.userObj = ([
                    emp.ID_employee,
                    emp.Employee_Login,
                    emp.Password,
                    emp.Surname,
                    emp.Name,
                    emp.Patronymic,
                    emp.Number_phone,
                    emp.Post_ID]
                )

            spisok_label = ["ID_Сотрудника", "Login", "Пароль", "Фамилия", "Имя", "Отчество", "Номер телефона",
                            "Должность"]

            for i in range(8):
                self.surname_label = QLabel(spisok_label[i])
                self.surname_label.setFixedHeight(30)
                layout_edit.addWidget(self.surname_label, 0, i)

            self.col = 0

            for i in range(len(self.userObj)):
                self.widget_employee = QLineEdit(str(self.userObj[i]))
                self.widget_employee.setReadOnly(True)
                layout_edit.addWidget(self.widget_employee, 1, self.col)
                self.col += 1

            # Настраиваем растяжение
            for i in range(8):
                layout_edit.setColumnStretch(i, 1)
            for i in range(2):
                layout_edit.setRowStretch(i, 1)

        layout_edit.setContentsMargins(10, 0, 10, 0)
        layout_edit.setSpacing(5)

        layout.addWidget(label_name)
        layout.addLayout(layout_edit)
        layout.addStretch()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.Save_password = QPushButton('Нзад')
        self.Save_password.clicked.connect(self.back)

        layout_button = QHBoxLayout()
        layout_button.addStretch()
        layout_button.addWidget(self.Save_password)
        layout_button.addStretch()
        layout_button.setContentsMargins(0, 0, 0, 0)
        layout_button.setSpacing(0)

        layout.addLayout(layout_button)
        layout.addStretch()

        self.setLayout(layout)
    def back(self):
        self.hide()

class AddEmpWindow(QWidget):
    def __init__(self, id):
        super().__init__()
        self.setWindowTitle('Новый пароль')
        self.setFixedSize(280, 450)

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

        layout = QVBoxLayout()
        layout_edit = QGridLayout()
        layout_edit.setContentsMargins(10, 0, 0, 10)
        layout_edit.setSpacing(5)
        spisok_label = ["ID_Сотрудника", "Login", "Пароль", "Фамилия", "Имя", "Отчество", "Номер телефона",
                        "Должность"]
        for i in range(8):
            self.name_label=QLabel(spisok_label[i])
            self.name_label.setFixedSize(120,30)
            layout_edit.addWidget(self.name_label,i,0)

        self.line_id=QLineEdit(str(id+1))
        self.line_id.setReadOnly(True)
        self.line_id.setFixedSize(120,30)
        self.line_login = QLineEdit()
        self.line_login.setFixedSize(120, 30)
        self.line_pswd = QLineEdit()
        self.line_pswd.setFixedSize(120, 30)
        self.line_surn = QLineEdit()
        self.line_surn.setFixedSize(120, 30)
        self.line_name = QLineEdit()
        self.line_name.setFixedSize(120, 30)
        self.line_patr = QLineEdit()
        self.line_patr.setFixedSize(120, 30)
        self.line_phone = QLineEdit()
        self.line_phone.setFixedSize(120, 30)
        self.line_post = QComboBox()
        self.line_post.addItems(["employee", "admin"])
        self.line_post.setFixedSize(120, 30)
        layout_edit.addWidget(self.line_id, 0, 1)
        layout_edit.addWidget(self.line_login, 1, 1)
        layout_edit.addWidget(self.line_pswd, 2, 1)
        layout_edit.addWidget(self.line_surn, 3, 1)
        layout_edit.addWidget(self.line_name, 4, 1)
        layout_edit.addWidget(self.line_patr, 5, 1)
        layout_edit.addWidget(self.line_phone, 6, 1)
        layout_edit.addWidget(self.line_post, 7, 1)

        self.save_button=QPushButton("Сохранить")
        self.save_button.setFixedSize(120,30)
        self.save_button.clicked.connect(self.chek_field)


        layout.addWidget(label_name)
        layout.addLayout(layout_edit)
        layout.addStretch()
        layout.addWidget(self.save_button, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addStretch()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setLayout(layout)

    def back(self):
        self.hide()
    def chek_field(self):
        if len(self.line_login.text())>0 and len(self.line_pswd.text())>0 and len(self.line_surn.text())>0 and len(self.line_name.text())>0  and len(self.line_phone.text())>0 and len(self.line_post.currentText())>0:
            if create_new_employee(int(self.line_id.text()), self.line_login.text(), self.line_pswd.text(),
                                self.line_surn.text(), self.line_name.text(), self.line_patr.text(),
                                self.line_phone.text(), self.line_post.currentText()) == 'Регистрация прошла успешно':
                QMessageBox.information(self, "Успешно", "Сотрудник сохранен!")
                mainWindowManager.employeeswindow.update_date((self.line_id.text()), self.line_login.text(), self.line_pswd.text(),
                                self.line_surn.text(), self.line_name.text(), self.line_patr.text(),
                                self.line_phone.text(), self.line_post.currentText())
                self.back()
            else:
                QMessageBox.warning(self, "Ошибка", "Такой логин уже существует!")
        else:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля")


class SubEmpWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Удаление сотрудника')
        self.setFixedSize(300, 180)

        layout = QVBoxLayout()

        label_name = QLabel("Магазин электроники 'PapiRus'")
        label_name.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_name.setFixedHeight(60)
        label_name.setStyleSheet("""
                                            QLabel {
                                                background-color: qlineargradient(x1: 0, y1: 1, x2: 1, y2: 0, stop: 0 #4B4D86, stop: 1 #8F93FF);
                                                color: #9AFF9A; 
                                                font-size: 17px;
                                            }
                                        """)

        layout_edit = QHBoxLayout()

        self.password_label = QLabel('Логин:')
        self.password_label.setStyleSheet("""
                                    QLabel {
                                        font-size: 15px;
                                    }
                                """)
        self.password_label.setFixedSize(100, 30)
        self.new_password_edit = QLineEdit()
        self.new_password_edit.setFixedSize(150, 30)

        layout_edit.addWidget(self.password_label)
        layout_edit.addWidget(self.new_password_edit)
        layout_edit.setContentsMargins(20, 10, 20, 0)
        layout_edit.setSpacing(10)

        self.Save_password = QPushButton('Потвердить')
        self.Save_password.clicked.connect(self.remove_emp)

        layout_button = QVBoxLayout()
        layout_button.addWidget(self.Save_password, alignment=Qt.AlignmentFlag.AlignCenter)
        layout_button.setContentsMargins(0, 0, 0, 0)
        layout_button.setSpacing(10)

        layout.addWidget(label_name)
        layout.addLayout(layout_edit)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addLayout(layout_button)

        self.setLayout(layout)
    def remove_emp(self):
        if len(self.new_password_edit.text())>0:
            if subtraction_employee(self.new_password_edit.text())=="Пользователь удалён":
                QMessageBox.information(self, "Успешно", "Сотрудник сохранен!")
                mainWindowManager.employeeswindow.update_date_emp()
                self.hide()
            else:
                QMessageBox.warning(self, "Ошибка", "Такой логин уже существует!")
        else:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля")



if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Создание менеджеров окон
    regAuthWindowManager = FirstWindowManager()
    mainWindowManager = SecondWindowManager()

    # Активация менеджера окон
    regAuthWindowManager.show()

    sys.exit(app.exec())


