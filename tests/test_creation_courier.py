import requests
import pytest
import allure
from ..helpers import *
from ..data import *


class TestCourierCreation:

    @allure.title('Проверка успешного создания курьера')
    def test_new_courier_success(self):      
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }       
        response = requests.post(f"{url_qa_scooter}{api_creation}", data=payload)
        
        assert response.status_code == 201
        assert response.text == '{"ok":true}'

        delete_user_after_test(payload["login"], payload["password"])



    @allure.title('Проверка, что нельзя создать двух одинаковых курьера')
    def test_two_same_couriers_fail(self):
        new_courier_info = register_new_courier_and_return_login_password()
        payload = {
            "login": new_courier_info[0],
            "password": new_courier_info[1],
            "firstName": new_courier_info[2]
        }
        response = requests.post(f"{url_qa_scooter}{api_creation}", data=payload)

        assert response.status_code == 409
        assert response.text == '{"code":409,"message":"Этот логин уже используется. Попробуйте другой."}'

        delete_user_after_test(payload["login"], payload["password"])

    @allure.title('Проверка отсутствия регистрации без передачи логина')
    def test_new_courier_without_login_fail(self):        
        password = generate_random_string(10)
        first_name = generate_random_string(10)        
        payload = {
            "login": '',
            "password": password,
            "firstName": first_name
        }       
        response = requests.post(f"{url_qa_scooter}{api_creation}", data=payload)
        
        assert response.status_code == 400
        assert response.text == '{"code":400,"message":"Недостаточно данных для создания учетной записи"}'

        



    
    

    




