from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QGridLayout, QScrollArea, \
    QStackedWidget, QFrame, QStackedLayout
from sqlalchemy import select


from db_DIC.db_session import get_db_session
from db_DIC.models import *
from ui.Templaet_main import  BaseWidgetProduct, CollapsibleNavBar

class EmployeesWindow(QWidget):
    search_employee=pyqtSignal()
    add_employee=pyqtSignal()
    sub_employee=pyqtSignal()

    def __init__(self, user):

        super().__init__()
        self.user = user
        self.init=self.init_ui()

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
        ## ИЗМЕНЯЕМАЯ ОБЛАСТЬ ОТ
        self.content_widget = QWidget()
        self.content_main_layout=QVBoxLayout(self.content_widget)
        self.choice_widget=QWidget()
        self.choice_layout=QVBoxLayout(self.choice_widget)
        self.choice_layout.setContentsMargins(0, 0, 0, 0)
        self.choice_layout.setSpacing(5)


        self.search_widget = QWidget()
        self.search_layout=QHBoxLayout(self.search_widget)
        self.search_label=QLabel("Login сотрудника:")
        self.search_label.setFixedSize(100, 30)
        self.search_LineEdit=QLineEdit()

        self.search_LineEdit.setMinimumSize(490,30)
        self.search_LineEdit.setFixedHeight(30)
        self.search_button=QPushButton("Найти")
        self.search_button.clicked.connect(self.search_employee)
        self.search_button.setFixedSize(100,30)
        self.search_layout.addWidget(self.search_label)
        self.search_layout.addWidget(self.search_LineEdit)
        self.search_layout.addWidget(self.search_button)
        self.search_layout.setContentsMargins(0, 0, 0, 0)
        self.search_layout.setSpacing(1)

        self.choice_button_widget=QWidget()
        self.choice_button_layout=QHBoxLayout(self.choice_button_widget)
        self.btn_add=QPushButton("Добавить")
        self.btn_add.setFixedSize(100, 30)
        self.btn_add.clicked.connect(self.add_employee)
        self.bth_del=QPushButton("Удалить")
        self.bth_del.setFixedSize(100, 30)
        self.bth_del.clicked.connect(self.sub_employee)
        self.choice_button_layout.addStretch(1)
        self.choice_button_layout.addWidget(self.btn_add)
        self.choice_button_layout.addStretch(1)
        self.choice_button_layout.addWidget(self.bth_del)
        self.choice_button_layout.addStretch(1)

        self.choice_layout.addWidget(self.search_widget)
        self.choice_layout.addWidget(self.choice_button_widget)

        self.content_main_layout.addWidget(self.choice_widget)

        self.table_widget=QWidget()
        self.layout_product_list = QGridLayout(self.table_widget)

        self.loop_add_emp()

        # Создаём область прокрутки и помещаем в неё content_widget
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidget(self.table_widget)
        self.scroll_area.setWidgetResizable(True)  # Позволяет содержимому подстраиваться под размер scroll_area

        self.content_main_layout.addWidget(self.scroll_area)
        ## ИЗМЕНЯЕМАЯ ОБЛАСТЬ КОНЕЦ
        # Добавляем scroll_area в content_stack
        content_layout.addWidget(self.content_widget)  # НАДО ВПИСАТЬ ВИДЖЕТ-ЛАЙФУТ С КОНТЕНТОМ ОБЛАСТИ

        # ДОБАВЛЯЮ БОКС С НАВ ПАЕНЛЬЮ И ОСНОВНОЙ КРНТЕНТНОЙ ОБЛАСТЬЮ
        self.main_layout.addWidget(self.content_frame)
        # Устанавливаем layout на content_widget
        self.setLayout(self.main_layout)

    def return_line(self):
        return self.search_LineEdit.text()

    def last_id_def(self):
        self.last_id=self.list_employee[-1][0]
        return self.last_id

    def update_date(self,id_emp, login, password, surname, name, patronymic, phone, post):
        self.hide()
        with get_db_session() as session:
            stmt = select(Employees)
            result = session.execute(stmt)
            employees = result.scalars().all()
            self.list_employee = []
            for emp in employees:
                self.list_employee.append([
                    emp.ID_employee,
                    emp.Employee_Login,
                    emp.Password,
                    emp.Surname,
                    emp.Name,
                    emp.Patronymic,
                    emp.Number_phone,
                    emp.Post_ID]
                )
        list_new_employee=[id_emp, login, password, surname, name, patronymic, phone, post]
        for j in range(8):
            self.widget_employee = QLineEdit(str(list_new_employee[j]))
            self.widget_employee.setReadOnly(True)
            self.layout_product_list.addWidget(self.widget_employee, self.row_count+1, self.col)
            self.col += 1
            if self.col >= 8:  # 5 колонок
                self.col = 0
        self.row_count += 1
        self.show()
    def loop_add_emp(self):
        self.hide()
        # try:
        #     self.clear_grid_layout(self.layout_product_list)
        #     print("Очистил")
        # except:
        #     print("Ещё не создан")
        with get_db_session() as session:
            stmt = select(Employees)
            result = session.execute(stmt)
            employees = result.scalars().all()
            self.list_employee = []
            for emp in employees:
                self.list_employee.append([
                    emp.ID_employee,
                    emp.Employee_Login,
                    emp.Password,
                    emp.Surname,
                    emp.Name,
                    emp.Patronymic,
                    emp.Number_phone,
                    emp.Post_ID]
                )
            spisok_label=["ID_Сотрудника","Login","Пароль","Фамилия","Имя","Отчество","Номер телефона","Должность"]

            for i in range(8):
                self.surname_label = QLabel(spisok_label[i])
                self.surname_label.setFixedHeight(30)
                self.layout_product_list.addWidget(self.surname_label,0,i)

            self.row_count = session.query(Employees).count()

            self.row = 1
            self.col = 0

            for i in range(self.row_count):
                for j in range(8):
                    self.widget_employee = QLineEdit(str(self.list_employee[i][j]))
                    self.widget_employee.setReadOnly(True)
                    self.layout_product_list.addWidget(self.widget_employee, self.row, self.col)
                    self.col += 1
                    if self.col >= 8:  # 5 колонок
                        self.col = 0
                        self.row += 1
            # Настраиваем растяжение
            for i in range(8):
                self.layout_product_list.setColumnStretch(i, 1)
            for i in range(self.row):
                self.layout_product_list.setRowStretch(i, 1)

        self.show()

    def clear_grid_layout(self, layout):

        #Полностью очищает QGridLayout: удаляет все виджеты и освобождает память.
        while layout.count():
            # Забираем элемент по индексу 0
            item = layout.takeAt(0)
            # Если элемент — виджет, удаляем его
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()  # Планируем безопасное удаление
            # Если элемент — вложенный макет, рекурсивно очищаем его
            elif item.layout() is not None:
                self.clear_grid_layout(item.layout())

    def update_date_emp(self):
        try:
            self.clear_grid_layout(self.layout_product_list)
            self.loop_add_emp()

        except:
            print("Ошибка обновление цикла emp")






















