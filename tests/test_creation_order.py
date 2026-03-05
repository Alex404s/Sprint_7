import requests
import pytest
import json
import allure
from ..helpers import *
from ..data import *

class TestCreationOrder:
    @allure.title('Проверка успешного создания заказа')
    @pytest.mark.parametrize('firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color',[
        [order_info_1['firstName'], order_info_1['lastName'], order_info_1['address'],  order_info_1['metroStation'],
         order_info_1['phone'], order_info_1['rentTime'], order_info_1['deliveryDate'], order_info_1['comment'], order_info_1['color']],
        [order_info_2['firstName'], order_info_2['lastName'], order_info_2['address'],  order_info_2['metroStation'],
         order_info_2['phone'], order_info_2['rentTime'], order_info_2['deliveryDate'], order_info_2['comment'], order_info_2['color']],
        [order_info_3['firstName'], order_info_3['lastName'], order_info_3['address'],  order_info_3['metroStation'],
         order_info_3['phone'], order_info_3['rentTime'], order_info_3['deliveryDate'], order_info_3['comment'], order_info_3['color']]])
    def test_creation_order_success(self, firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color):
        payload = {        
            "firstName" : firstName,
            "lastName" : lastName,
            "address" : address,
            "metroStation" : metroStation,
            "phone" : phone,
            "rentTime" : rentTime,
            "deliveryDate" : deliveryDate,
            "comment" : comment,
            "color" : color
            }
        
        json_payload = json.dumps(payload)
        response = requests.post(f"{url_qa_scooter}{api_orders}", data= json_payload)
        response_text = response.json()
        assert response.status_code == 201
        assert "track" in response_text

    @allure.title('Проверка получения списка заказов')   
    def test_get_list_oreder_success(self):
        response = requests.get(f"{url_qa_scooter}{api_orders}")
        response_text = response.json()

        assert response.status_code == 200
        assert "orders" in response_text
      
      
