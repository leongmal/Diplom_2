class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru'
    CREATE_USER = '/api/auth/register'
    LOGIN_USER = '/api/auth/login'
    UPDATE_USER = '/api/auth/user'
    CREATE_ORDER = '/api/orders'
    GET_ORDERS_USER = '/api/orders'
    DELETE_USER = '/api/auth/user'


class DataResponse:
    CREATE_REGISTERED_USER = {"success": False,"message": "User already exists"}
    CREATE_USER_WITHOUT_FIELD_FILLED= {"success": False, "message": "Email, password and name are required fields"}
    AUTHORIZATION_INCORRECT_USERNAME_AND_PASSWORD = {"success": False,"message": "email or password are incorrect"}
    ORDER_WITHOUT_INGREDIENTS = {"success": False,"message": "Ingredient ids must be provided"}


class Ingredients:
    BODY_NOT_INGREDIENTS = { 'ingredients': []}
    BODY_INVALID_HASH_INGREDIENT = {'ingredients': ['71d1f5a91d1f82001bdaaa6c1']}

    @staticmethod
    def ingredients_body():
        bun = '61c0c5a71d1f82001bdaaa6c'
        main = '61c0c5a71d1f82001bdaaa6e'
        souse = '61c0c5a71d1f82001bdaaa73'
        return { 'ingredients': [bun, main, souse]}
