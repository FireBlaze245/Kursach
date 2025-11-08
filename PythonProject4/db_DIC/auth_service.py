import faulthandler

from sqlalchemy import select

from db_DIC.db_session import get_db_session
from db_DIC.models import *

faulthandler.enable()

class AppState:
    currentUser = None

class User:
    def __init__(self, login, role, password):
        self.login = login
        self.role = role
        self.password=password

def register_user( login: str, password: str):

    with get_db_session() as session:
        # Проверка на уникальность введенного логина
        stmt = select(Users).where(Users.Login_user == login)
        loginExists = session.scalar(stmt)
        # Такой логин уже существует
        if loginExists:
            return 'Введенный логин уже существует'

        stmt = select(Employees).where(Employees.Employee_Login == login)
        loginExists = session.scalar(stmt)

        # Такой логин уже существует
        if loginExists:
            return 'Введенный логин уже существует'

        newUser = Users(Login_user=login, Password=password, Post='User')
        session.add(newUser)
        AppState.currentUser = User(login=newUser.Login_user,role=newUser.Post, password=newUser.Password)
        return 'Регистрация прошла успешно'

def authorize_user(login: str, password: str) :
    with get_db_session() as session:
        #Получение пользователя по логину
        stmt = select(Users).where(Users.Login_user == login)
        userObj = session.scalar(stmt)
        loginExists = session.scalar(stmt)

        if loginExists:
            # Проверка на существование пользователя
            if userObj:
                if userObj.Password == password:
                    AppState.currentUser = User(login=userObj.Login_user, role=userObj.Post, password=userObj.Password)
                    return 'Авторизация прошла успешно'

        stmt = select(Employees).where(Employees.Employee_Login == login)
        userObj = session.scalar(stmt)
        loginExists = session.scalar(stmt)
        if loginExists:
            # Проверка на существование пользователя
            if userObj:
                if userObj.Password == password:
                    AppState.currentUser = User(login=userObj.Employee_Login, role=userObj.Post_ID, password=userObj.Password)
                    return 'Авторизация прошла успешно'

        return 'Неверный логин или пароль'

def create_new_employee(id_emp, login, password, surname, name, patronymic, phone, post):
    with get_db_session() as session:
        # Проверка на уникальность введенного логина
        stmt = select(Employees).where(Employees.Employee_Login == login)
        loginExists = session.scalar(stmt)
        # Такой логин уже существует
        if loginExists:
            return 'Введенный логин уже существует'

        newUser = Employees(ID_employee= id_emp ,Employee_Login=login, Password=password, Surname=surname, Name=name,Number_phone=phone, Post_ID=post,Patronymic=patronymic)
        session.add(newUser)
        return 'Регистрация прошла успешно'

def subtraction_employee(login):
    with get_db_session() as session:
        # Проверка на уникальность введенного логина
        stmt = select(Employees).where(Employees.Employee_Login == login)
        loginExists = session.scalar(stmt)
        if loginExists:
            emp = session.query(Employees).filter(Employees.Employee_Login == login).first()
            session.delete(emp)
            session.commit()
            print("Пользователь удалён")
            return "Пользователь удалён"
        else:
            print("Пользователь не найден")
            return "Пользователь не найден"

