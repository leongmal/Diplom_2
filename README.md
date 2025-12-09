# Diplom_2
Второе задание

 Автотесты для API Stellar Burgers.

  1.Фреймворк:
  Pytest - основа написания тестов
  Аllure-pytest - отчет тестирования

  2.Необходимые установки :
  pip install pytest
  pip install -r requirements.txt
  pip install allure-pytest

  3.Команда для запуска тестов:
  pytest -v
  pytest --alluredir=./allure-results
  # запустить все тесты и записать отчет
  allure serve ./allure-results
  # посмотреть отчет по прогону htm
