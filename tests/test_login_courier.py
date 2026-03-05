import requests
import pytest
import json
from ..helpers import *
from ..data import *

class TestLoginCourier:

    @allure.title('Проверка успешной авторизации')
    def test_login_courier_success(self):
        new_courier_info = register_new_courier_and_return_login_password()
        payload = {
            "login": new_courier_info[0],
            "password": new_courier_info[1]            
        }         
        response = requests.post(f"{url_qa_scooter}{api_login}", data=payload)
        response_text = response.json()

        assert response.status_code == 200
        assert "id" in response_text           
        delete_user_after_test(payload["login"], payload["password"])

    @allure.title('Проверка попытки авторизации без ввода пароля')
    def test_login_courier_without_password_fail(self):
        new_courier_info = register_new_courier_and_return_login_password()
        payload = {
            "login": new_courier_info[0],
            "password": ''            
        }        
        response = requests.post(f"{url_qa_scooter}{api_login}", data=payload)  

        assert response.status_code == 400
        assert response.text == '{"code":400,"message":"Недостаточно данных для входа"}'
        
        payload_new_courier = {
            "login": new_courier_info[0],
            "password": new_courier_info[1]            
        }
        delete_user_after_test(payload_new_courier["login"], payload_new_courier["password"])


    @allure.title('Проверка авторизации незарегистрированным пользователем')
    def test_login_unnamed_courier_fail(self):        
        login = generate_random_string(10)
        password = generate_random_string(10)
        payload = {
            "login": login,
            "password": password            
        }        
        response = requests.post(f"{url_qa_scooter}{api_login}", data=payload)        

        assert response.status_code == 404
        assert response.text == '{"code":404,"message":"Учетная запись не найдена"}'   
