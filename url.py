
class URL:
    BASE_URL = "http://qa-scooter.praktikum-services.ru"
    COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"
    ORDERS_ENDPOINT = f"{BASE_URL}/api/v1/orders"
    ACCEPT_ORDER_ENDPOINT = f"{ORDERS_ENDPOINT}/accept"
    CANCEL_ORDER_ENDPOINT = f"{ORDERS_ENDPOINT}/cancel"
    DATA_ORDER_ENDPOINT = f"{ORDERS_ENDPOINT}/track"
    FINISH_ORDER_ENDPOINT = f"{ORDERS_ENDPOINT}/finish"
    LOGIN_COURIER_ENDPOINT = f"{COURIER_ENDPOINT}/login"


    #CREATE_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"
    #DELETE_COURIER_ENDPOINT = f"{BASE_URL}/api/v1/courier"

    #CREATE_ORDER_ENDPOINT = f"{BASE_URL}/api/v1/orders"
    #ORDER_LIST_ENDPOINT = f"{BASE_URL}/api/v1/orders"

