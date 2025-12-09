import random


class DataCreateUser:

    @staticmethod
    def generate_body():
        return {"email": f'post-{random.randint(2000, 9999)}@yandex.ru',
                "password": f'{random.randint(200000, 999999)}a',
                "name": f'anTon{random.randint(200, 999)}'
                }
