class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru'
    CREATE_USER = '/api/auth/register'
    LOGIN_USER = '/api/auth/login'
    UPDATE_USER = '/api/auth/user'
    CREATE_ORDER = '/api/orders'
    GET_ORDERS_USER = '/api/orders'
    DELETE_USER = '/api/auth/user'


class DataResponse:
    CREATING_REGISTERED_USER = {"success": False,"message": "User already exists"}


class Ingredients:
    BODY_NOT_INGREDIENTS = { 'ingredients': []}
    BODY_INVALID_HASH_INGREDIENT = {'ingredients': ['71d1f5a91d1f82001bdaaa6c1']}
