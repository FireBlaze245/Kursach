from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, pyqtSignal
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QLabel, QFrame, QHBoxLayout, QPushButton, QStackedWidget, \
    QLineEdit, QMessageBox, QComboBox, QGridLayout
from sqlalchemy import select

from db_DIC.auth_service import AppState
from db_DIC.db_session import get_db_session
from db_DIC.models import *


class AnimatedNavButton(QPushButton):
    def __init__(self,  text, description, parent=None):
        """
        Конструктор класса анимированный кнопки навигации.

        Параметры:
        - icon_path: путь к файлу иконки (не используется в текущей реализации)
        - text: текст кнопки (название раздела)
        - description: описание раздела, появляется при наведении
        - parent: родительский виджет (по умолчанию None)
        """
        # Вызов конструктора родительского класса
        super().__init__(parent)

        # Устанавливаем пустой текст, так как будем использовать кастомную разметку
        self.setText("")
        # Фиксированный размер кнопки
        self.setFixedSize(280, 60)
        # Изменение курсора при наведении на кнопку
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        # Сохраняем переданные параметры как атрибуты объекта (self)

        self.text = text
        self.description = description

        # Создаем горизонтальный layout для размещения иконки и текста
        self.main_layout = QHBoxLayout(self)
        # Устанавливаем отступы от краев кнопки
        self.main_layout.setContentsMargins(10, 0, 0, 0)

        # Создаем виджет для отображения иконки
        self.icon_label = QLabel()
        self.icon_label.setFixedSize(30, 30)

        # Прозрачный фон для иконки
        self.icon_label.setStyleSheet("background: transparent;")

        # Создаем виджет для текста и описания (изначально скрыт)
        self.text_widget = QWidget()
        # Вертикальный layout для текста
        self.text_layout = QVBoxLayout(self.text_widget)
        self.text_layout.setContentsMargins(0, 0, 0, 0)
        self.text_layout.setSpacing(2)  # Расстояние между элементами

        # Заголовок кнопки (название раздела)
        self.title_label = QLabel(text)
        self.title_label.setStyleSheet("""
            background: transparent;
            color: #ecf0f1; 
            font-weight: bold;
            font-size: 15px;
        """)

        # Описание раздела (появляется при наведении)
        self.desc_label = QLabel(description)
        self.desc_label.setStyleSheet("""
            background: transparent;
            color: #ecf0f1; 
            font-size: 14px;
        """)

        # Разрешаем перенос текста на несколько строк
        self.desc_label.setWordWrap(True)

        # Добавляем заголовок и описание в layout
        self.text_layout.addWidget(self.title_label)
        self.text_layout.addWidget(self.desc_label)
        # Изначально текст скрыт (нулевая ширина)
        self.text_widget.setFixedWidth(0)
        self.text_widget.setVisible(False)

        # Добавляем иконку и текстовый виджет в основной layout
        self.main_layout.addWidget(self.icon_label)
        self.main_layout.addWidget(self.text_widget)

        # Создаем анимацию для плавного раскрытия текста
        self.animation = QPropertyAnimation(self.text_widget, b"maximumWidth")
        self.animation.setDuration(2000)  # Длительность анимации в миллисекундах
        # Плавная кривая анимация
        self.animation.setEasingCurve(QEasingCurve.Type.OutCubic)

        # Стиль кнопки
        self.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: none;
                border-radius: 10px;
                text-align: left;
            }
            QPushButton: hover{
                background-color: #2c3e50; /* Темно-синий при наведении */
            }
        """)

    def enterEvent(self, event):
        """
        Обработчик события наведения курсора на кнопку.
        Вызывается автоматически при наведении мыши на виджет.
        """
        # Показываем текстовый виджет
        self.text_widget.setVisible(True)
        # Запускаем анимацию раскрытия от 0 до 150 пикселей
        self.animation.setStartValue(0)
        self.animation.setEndValue(150)
        self.animation.start()
        # Вызов родительского обработчика события
        super().enterEvent(event)

    def leaveEvent(self, event):
        """
        Обработчик события ухода курсора с кнопки.
        Вызывается автоматически при уходе мыши с виджета.
        """
        # Запускаем анимацию сворачивания от 150 до 0 пикселей
        self.animation.setStartValue(150)
        self.animation.setEndValue(0)
        # После завершения анимации скрываем текстовый виджет
        self.animation.finished.connect(lambda: self.text_widget.setVisible(False))
        self.animation.start()
        # Вызов родительского обработчика события
        super().leaveEvent(event)



class CollapsibleNavBar(QFrame):
    switchToMainPage = pyqtSignal()
    switchToSearch = pyqtSignal()
    switchToProfile = pyqtSignal()
    switchToYourOrders = pyqtSignal()
    switchToOrders = pyqtSignal()
    switchToEmployees= pyqtSignal()

    def __init__(self, parent=None):
        # Вызов конструктора родительского класса
        super().__init__(parent)
        # Изначально панель свернута (узкая)
        self.setFixedWidth(70)
        # Ширина панели в раскрытом состоянии
        self.expanded_width = 250
        # Флаг состояния панели (свернута/развернута)
        self.is_expanded = False

        # Анимация для изменения ширины всей панели
        self.animation = QPropertyAnimation(self, b"minimumWidth")
        self.animation.setDuration(300)  # Длительность анимации
        # Плавная кривая анимация
        self.animation.setEasingCurve(QEasingCurve.Type.OutCubic)

        # Стиль панели навигации
        self.setStyleSheet("""
            QFrame {
                background-color: #79DDFF;
                border: none;
            }
        """)

        # Инициализация пользовательского интерфейса
        self.setup_ui()

    def setup_ui(self):

        """
        Настройка пользовательского интерфейса панели навигации.
        Создает и размещает все элементы интерфейса.
        """
        # Вертикальный layout для панели навигации
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 20, 5, 20)  # Отступы
        layout.setSpacing(10)  # Расстояние между элементами

        # Заголовок навигации (иконка в свернутом состоянии)
        self.nav_header = QLabel("☰")  # Иконка меню
        self.nav_header.setStyleSheet("""
            QLabel {
                color: #ecf0f1; /* Светлый цвет текста */
                font-weight: bold;
                font-size: 18px;
                padding: 10px;
            }
        """)
        # Выравнивание по центру
        self.nav_header.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.nav_header)

        # Добавляем пустое пространство
        layout.addSpacing(20)
        # Список кнопок навигации
        self.nav_buttons = []

        # Данные для создания кнопок: (иконка, текст, описание)
        self.parameter_cat="Main"
        buttons_data = [
            ("🔎", "Поиск", "Поиск товаров", "Search", ["User", "admin", "employee"], self.switchToSearch),
            ("🏠", "Главная страница", "Список товаров","Main",["User", "admin", "employee"], self.switchToMainPage),
            ("👤", "Профиль", "Ваши данные и настройки","Profile",["User", "admin", "employee"], self.switchToProfile),
            ("🛒", "Ваши заказы", "Ваши заказы","YourOrder",["User"], self.switchToYourOrders),
            ("🖥️", "Все заказы", "Управление заказами", "Orders", ["admin", "employee"], self.switchToOrders),
            ("🥸", "Сотрудники", "Таблица Сотрудников", "Employees",["admin"], self.switchToEmployees)

        ]

        # Создаем кнопки на основе данных
        for icon, text, desc, log, roles, urls in buttons_data:
            if AppState.currentUser.role in roles:
                # Создаем анимированную кнопку
                btn = AnimatedNavButton( text, desc)
                # Используем эмодзи вместо иконок (для простоты)
                btn.icon_label.setText(icon)
                btn.icon_label.setStyleSheet("font-size: 20px; background: transparent; color: #ecf0f1;")
                # Подключаем обработчик клика (лямбда-функция для передачи текста кнопки)
                btn.clicked.connect(urls)
                # Добавляем кнопку в layout
                layout.addWidget(btn)
                # Сохраняем ссылку на кнопку в списке
                self.nav_buttons.append(btn)

        # Добавляем растягивающее пространство, чтобы кнопки были сверху
        layout.addStretch()

        # Кнопка выхода
        self.exit_btn = QPushButton("🚪")  # Иконка выхода
        self.exit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.exit_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: black;
                border: none;
                border-radius: 8px;
                padding: 12px;
                font-weight: bold;
                font-size: 20px;
            }
            QPushButton:hover {
                background-color: #2c3e50; /* Темнее при наведении */
            }
        """)
        # Подключаем обработчик закрытия приложения

        self.exit_btn.clicked.connect(lambda: (self.window() and self.window().close()))


        layout.addWidget(self.exit_btn)






    # Рекомендуется добавить метод в сам класс CustomerWindow
    # Вот как это может выглядеть внутри класса:



    def enterEvent(self, event):
        """
        Обработчик события наведения курсора на панель навигации.
        Раскрывает панель при наведении.
        """
        # Если панель свернута - раскрываем ее
        if not self.is_expanded:
            self.is_expanded = True
            # Анимация от текущей ширины до полной ширины
            self.animation.setStartValue(self.width())
            self.animation.setEndValue(self.expanded_width)
            self.animation.start()

            # Меняем заголовок с иконки на текст при раскрытии
            self.nav_header.setText("Меню")

        # Вызов родительского обработчика события
        super().enterEvent(event)

    def leaveEvent(self, event):
        """
        Обработчик события ухода курсора с панели навигации.
        Сворачивает панель, когда курсор уходит.
        """
        # Если панель раскрыта - сворачиваем ее
        if self.is_expanded:
            # Проверяем, что курсор действительно покинул область панели
            if not self.underMouse():
                self.is_expanded = False
                # Анимация от текущей ширины до свернутой ширины
                self.animation.setStartValue(self.width())
                self.animation.setEndValue(70)
                self.animation.start()

                # Возвращаем иконку заголовка при сворачивании
                self.nav_header.setText("☰")
        # Вызов родительского обработчика события
        super().leaveEvent(event)

class BaseWidgetProduct(QWidget):
    def __init__(self, product_data):
        super().__init__()

        # Создаём рамку
        frame = QFrame()
        frame.setStyleSheet("""
        QFrame {
            background-color: white;
            border-style: solid;
            border-width: 1px;
            border-color: black;
        }
        """)

        # Основной макет виджета
        layout_product = QVBoxLayout()
        self.setLayout(layout_product)

        # Макет для содержимого рамки
        frame_layout = QVBoxLayout(frame)
        frame_layout.setSpacing(20)
        frame_layout.setContentsMargins(5, 20, 5, 20)

        # Название товара
        self.name_product = QLabel(product_data[1])
        self.name_product.setMinimumSize(130, 30)
        self.name_product.setWordWrap(True)
        # Блок цены
        price_layout = QHBoxLayout()
        price_label = QLabel("Цена: ")

        price_label.setFixedSize(40, 30)
        price_value = QLabel(str(product_data[3])+' руб')
        price_value.setMinimumSize(90, 30)
        price_value.setFixedHeight(30)
        price_layout.addWidget(price_label)
        price_layout.addWidget(price_value)
        price_layout.setSpacing(1)
        price_layout.setContentsMargins(0, 0, 0, 0)

        # Блок «Добавить в корзину»
        layout_cor = QHBoxLayout()
        if AppState.currentUser.role=="User":
            add_to_cart_button = QPushButton("Добавить в \nкорзину")

            add_to_cart_button.setStyleSheet("""
            QPushButton {
                background-color: #79DDFF;
                color: black;
                font-size: 10px;
            }
            """)
            add_to_cart_button.setMinimumSize(75, 30)

            self.counter = QLineEdit("0")
            self.counter.setReadOnly(True)
            self.counter.setMinimumSize(30, 30)
            self.counter_layout=QVBoxLayout()
            self.add_button=QPushButton("▲")
            self.add_button.clicked.connect(self.add_increase_count)
            self.add_button.setFixedSize(15,15)
            self.sub_button=QPushButton("▼")
            self.sub_button.clicked.connect(self.sub_increase_count)
            self.sub_button.setFixedSize(15,15)
            self.counter_layout.addWidget(self.add_button)
            self.counter_layout.addWidget(self.sub_button)
            self.counter_layout.setSpacing(0)
            self.counter_layout.setContentsMargins(0, 0, 0, 0)
            layout_cor.addWidget(add_to_cart_button)
            layout_cor.addWidget(self.counter)
            layout_cor.addLayout(self.counter_layout)

        else:
            self.quantity_label=QLabel("Товара осталось:")
            self.quantity_lineedit=QLineEdit(str(product_data[2]))
            self.quantity_lineedit.setFixedSize(30, 30)
            self.quantity_lineedit.setReadOnly(True)
            layout_cor.addWidget(self.quantity_label)
            layout_cor.addWidget(self.quantity_lineedit)


        layout_cor.setSpacing(5)
        layout_cor.setContentsMargins(0, 0, 0, 0)
        # Добавляем всё в макет рамки
        frame_layout.addWidget(self.name_product)
        frame_layout.addLayout(price_layout)
        frame_layout.addLayout(layout_cor)

        # Добавляем рамку в основной макет виджета
        layout_product.addWidget(frame)

    def add_increase_count(self):
        with get_db_session() as session:
            stmt = select(Product).where(Product.Name_product == self.name_product.text())
            result = session.execute(stmt)
            employees = result.scalars().all()

            for product in employees:
                self.product_add = ([
                    product.ID_product,
                    product.Name_product,
                    product.Quantity,
                    product.Price,
                    product.ID_department]
                )
            current_count = int(self.counter.text())
            if self.product_add[2]>current_count:
                self.counter.setText(str(current_count + 1))
            else:
                QMessageBox.information(self, "Ошибка", "Товара больше нет!\n🥲")


    def sub_increase_count(self):
        current_count = int(self.counter.text())
        if current_count>0:
            self.counter.setText(str(current_count - 1))
        else:
            QMessageBox.warning(self,"Ошибка", "Нельзя уменьшить")

class order_for_emp(QWidget):
    def __init__(self,order_user):
        super().__init__()
        self.sum_of_price=0
        self.row_p = 1
        self.col_p = 0
        with get_db_session() as session:

            # Создаём рамку
            frame = QFrame()
            frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-style: solid;
                border-width: 1px;
                border-color: black;
            }
            """)

            # Основной макет виджета
            layout_product = QHBoxLayout()
            self.setLayout(layout_product)

            # Макет для содержимого рамки
            frame_layout = QHBoxLayout(frame)
            frame_layout.setSpacing(20)
            frame_layout.setContentsMargins(5, 20, 5, 20)

            # Логин User
            self.login_layout=QVBoxLayout()
            self.login_layout.addStretch()
            self.login_label=QLabel("Логин: ")
            self.login_label.setMaximumSize(200,30)
            self.login_line = QLabel(order_user[1])
            self.login_line.setMaximumSize(200,30)
            self.login_line.setWordWrap(True)
            self.login_layout.addWidget(self.login_label)
            self.login_layout.addWidget(self.login_line)
            frame_layout.addLayout(self.login_layout)
            self.login_layout.setSpacing(5)
            self.login_layout.setContentsMargins(10, 0, 0, 10)

            # блок Статуса
            self.status_layout=QVBoxLayout()
            self.status_layout.addStretch()
            self.status_label=QLabel("Статус: ")
            self.status_label.setMaximumSize(200,30)
            self.status_box=QComboBox()
            self.status_box.setMaximumSize(200,30)
            self.status_box.addItems(["Готов", "Ожидание"])
            self.status_button=QPushButton("Сохранить")
            self.status_button.setMaximumSize(200,30)
            self.status_layout.addWidget(self.status_label)
            self.status_layout.addWidget(self.status_box)
            self.status_layout.addWidget(self.status_button)
            self.status_layout.setSpacing(5)
            self.status_layout.setContentsMargins(10, 0, 0, 10)
            frame_layout.addLayout(self.status_layout)

            frame_grid = QFrame()
            frame_grid.setStyleSheet("""
                        QFrame {
                            background-color: white;
                            border-style: solid;
                            border-width: 1px;
                            border-color: black;
                        }
                        """)
            self.product_grid=QGridLayout(frame_grid)
            stmt=select(OrderStructure).where(OrderStructure.ID_order==order_user[0])
            result = session.execute(stmt)
            orders_structure = result.scalars().all()
            list_orders = []

            for order in orders_structure:
                list_orders.append([
                    order.ID,
                    order.ID_order,
                    order.Quantity,
                    order.ID_product

                ])
            spisok_label=["Имя товара","Количество","Цена за шт","Цена"]
            for i in range(4):
                self.widget=QLabel(spisok_label[i])
                self.product_grid.addWidget(self.widget,0,i)

            row_count = session.query(OrderStructure).where(OrderStructure.ID_order==order_user[0]).count()

            for i in range(row_count):
                stmt = select(Product).where(Product.ID_product == list_orders[i][3])
                result = session.execute(stmt)
                products = result.scalars().all()
                for product in products:
                    self.list_product=([
                        product.ID_product,
                        product.Name_product,
                        product.Quantity,
                        product.Price,
                        product.ID_department
                    ])
                self.name_product = QLabel(self.list_product[1])
                self.name_product.setMinimumSize(130, 30)
                self.name_product.setWordWrap(True)
                self.product_grid.addWidget(self.name_product,self.row_p,self.col_p)
                self.col_p+=1
                self.quantity=QLabel(str(list_orders[i][2]))
                self.product_grid.addWidget(self.quantity, self.row_p, self.col_p)
                self.col_p += 1
                self.price_product=QLabel(str(self.list_product[3])+" руб")
                self.product_grid.addWidget(self.price_product, self.row_p, self.col_p)
                self.col_p += 1
                self.price=QLabel(str(list_orders[i][2]*self.list_product[3])+" руб")
                self.product_grid.addWidget(self.price, self.row_p, self.col_p)
                self.sum_of_price+=list_orders[i][2]*self.list_product[3]
                self.col_p = 0
                self.row_p+=1

            frame_layout.addWidget(frame_grid)#self.product_grid

            # Блок цены
            price_layout = QVBoxLayout()
            price_layout.addStretch()
            price_label = QLabel("Цена: ")
            price_label.setFixedSize(40, 30)
            price_value = QLabel(str(self.sum_of_price)+" руб")# Функция суммы продуктов
            price_value.setFixedSize(100, 30)

            price_layout.addWidget(price_label)
            price_layout.addWidget(price_value)
            price_layout.setSpacing(10)
            price_layout.setContentsMargins(0, 0, 5, 10)
            frame_layout.addLayout(price_layout)

            layout_product.addWidget(frame)

