from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLineEdit, QLabel, QGridLayout, QScrollArea, \
    QStackedWidget, QFrame, QStackedLayout, QComboBox
from sqlalchemy import select


from db_DIC.db_session import get_db_session
from db_DIC.models import *
from ui.Templaet_main import  BaseWidgetProduct, CollapsibleNavBar

class SearchWindow(QWidget):
    def __init__(self, user):

        super().__init__()
        self.user = user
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
        ## START
        self.content_widget = QWidget()
        self.content_main_layout = QVBoxLayout(self.content_widget)

        self.search_widget = QWidget()
        self.search_layout = QHBoxLayout(self.search_widget)
        self.search_label = QLabel("Login сотрудника:")
        self.search_label.setFixedSize(100, 30)
        self.search_ComboBox = QComboBox()
        with get_db_session() as session:
            stmt=select(Department)
            result = session.execute(stmt)
            departments = result.scalars().all()
            self.list_department = []
            for dep in departments:
                self.list_department.append([
                    dep.ID_department,
                    dep.Name_department,
                    dep.product]
                )
            self.dep_row_count = session.query(Department).count()

            for i in range(self.dep_row_count):
                self.search_ComboBox.addItem(str(self.list_department[i][1]),self.list_department[i][0])


        self.search_ComboBox.setMinimumSize(490, 30)
        self.search_ComboBox.setFixedHeight(30)
        self.search_button = QPushButton("Найти")
        self.search_button.clicked.connect(self.update_date_dep)
        self.search_button.setFixedSize(100, 30)
        self.search_layout.addWidget(self.search_label)
        self.search_layout.addWidget(self.search_ComboBox)
        self.search_layout.addWidget(self.search_button)
        self.search_layout.setContentsMargins(0, 0, 0, 0)
        self.search_layout.setSpacing(1)
        self.content_main_layout.addWidget(self.search_widget)


        self.table_widget = QWidget()
        self.layout_product_list = QGridLayout(self.table_widget)
        self.loop_add_dep()


        # Добавление контентной области в основной layout

        # Создаём виджет для содержимого (на него повесим layout с товарами)

        # Создаём область прокрутки и помещаем в неё content_widget
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidget(self.table_widget)
        self.scroll_area.setWidgetResizable(True)  # Позволяет содержимому подстраиваться под размер scroll_area

        # Добавляем scroll_area в content_stack (а не page)

        self.content_main_layout.addWidget(self.scroll_area)
        ## ИЗМЕНЯЕМАЯ ОБЛАСТЬ КОНЕЦ
        # Добавляем scroll_area в content_stack
        content_layout.addWidget(self.content_widget)

        self.main_layout.addWidget(self.content_frame)
        # Устанавливаем layout на content_widget
        self.setLayout(self.main_layout)
    def loop_add_dep(self):
        self.hide()

        with get_db_session() as session:
            stmt = select(Product)
            result = session.execute(stmt)
            products = result.scalars().all()
            list_products = []

            for product in products:
                list_products.append([
                    product.ID_product,
                    product.Name_product,
                    product.Quantity,
                    product.Price,
                    product.ID_department
                ])

            row_count = session.query(Product).count()

            self.row = 0
            self.col = 0

            for i in range(row_count):
                if list_products[i][4]==self.search_ComboBox.currentData():
                    card = BaseWidgetProduct(list_products[i])
                    self.layout_product_list.addWidget(card, self.row, self.col)
                    self.col += 1
                    if self.col >= 5:  # 5 колонок
                        self.col = 0
                        self.row += 1

            # Настраиваем растяжение
            for i in range(5):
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

    def update_date_dep(self):
        try:
            self.clear_grid_layout(self.layout_product_list)
            self.loop_add_dep()
        except:
            print("Ошибка обновление цикла dep")















