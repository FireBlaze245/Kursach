from typing import Optional
import decimal

from sqlalchemy import DECIMAL, ForeignKeyConstraint, Index, Integer, String, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass


class Department(Base):
    __tablename__ = 'department'

    ID_department: Mapped[int] = mapped_column(Integer, primary_key=True)
    Name_department: Mapped[str] = mapped_column(String(255), nullable=False)
    Storage_location: Mapped[str] = mapped_column(String(255), nullable=False)

    product: Mapped[list['Product']] = relationship('Product', back_populates='department')


class Employees(Base):
    __tablename__ = 'employees'
    __table_args__ = (
        Index('Employee_Login_UNIQUE', 'Employee_Login', unique=True),
        Index('ID_employee_UNIQUE', 'ID_employee', unique=True)
    )

    ID_employee: Mapped[int] = mapped_column(Integer, primary_key=True)
    Employee_Login: Mapped[str] = mapped_column(String(45), nullable=False)
    Password: Mapped[str] = mapped_column(String(45), nullable=False)
    Surname: Mapped[str] = mapped_column(String(100), nullable=False)
    Name: Mapped[str] = mapped_column(String(100), nullable=False)
    Number_phone: Mapped[str] = mapped_column(String(11), nullable=False)
    Post_ID: Mapped[str] = mapped_column(String(45), nullable=False)
    Patronymic: Mapped[Optional[str]] = mapped_column(String(100))


class Users(Base):
    __tablename__ = 'users'

    Login_user: Mapped[str] = mapped_column(String(100), primary_key=True)
    Password: Mapped[str] = mapped_column(String(255), nullable=False)
    Post: Mapped[Optional[str]] = mapped_column(String(255), server_default=text("'User'"))

    orders_users: Mapped[list['OrdersUsers']] = relationship('OrdersUsers', back_populates='users')


class OrdersUsers(Base):
    __tablename__ = 'orders_users'
    __table_args__ = (
        ForeignKeyConstraint(['Login_user'], ['users.Login_user'], name='order'),
        Index('order_idx', 'Login_user')
    )

    ID_order: Mapped[int] = mapped_column(Integer, primary_key=True)
    Login_user: Mapped[Optional[str]] = mapped_column(String(100))
    Status: Mapped[Optional[str]] = mapped_column(String(50))

    users: Mapped[Optional['Users']] = relationship('Users', back_populates='orders_users')
    order_structure: Mapped[list['OrderStructure']] = relationship('OrderStructure', back_populates='orders_users')


class Product(Base):
    __tablename__ = 'product'
    __table_args__ = (
        ForeignKeyConstraint(['ID_department'], ['department.ID_department'], name='product_ibfk_1'),
        Index('ID_department', 'ID_department')
    )

    ID_product: Mapped[int] = mapped_column(Integer, primary_key=True)
    Name_product: Mapped[str] = mapped_column(String(255), nullable=False)
    Price: Mapped[decimal.Decimal] = mapped_column(DECIMAL(10, 2), nullable=False)
    Quantity: Mapped[Optional[int]] = mapped_column(Integer, server_default=text("'0'"))
    ID_department: Mapped[Optional[int]] = mapped_column(Integer)

    department: Mapped[Optional['Department']] = relationship('Department', back_populates='product')
    order_structure: Mapped[list['OrderStructure']] = relationship('OrderStructure', back_populates='product')


class OrderStructure(Base):
    __tablename__ = 'order_structure'
    __table_args__ = (
        ForeignKeyConstraint(['ID_order'], ['orders_users.ID_order'], name='order_structure_ibfk_2'),
        ForeignKeyConstraint(['ID_product'], ['product.ID_product'], name='order_structure_ibfk_1'),
        Index('ID_order', 'ID_order'),
        Index('ID_product', 'ID_product')
    )

    ID: Mapped[int] = mapped_column(Integer, primary_key=True)
    ID_order: Mapped[int] = mapped_column(Integer, nullable=False)
    Quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    ID_product: Mapped[Optional[int]] = mapped_column(Integer)

    orders_users: Mapped['OrdersUsers'] = relationship('OrdersUsers', back_populates='order_structure')
    product: Mapped[Optional['Product']] = relationship('Product', back_populates='order_structure')
