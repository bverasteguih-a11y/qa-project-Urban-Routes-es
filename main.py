import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    # Dirección
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.results-text .button.round')

    # Tarifas
    comfort_tariff_card = (By.XPATH, "//div[@class='tcard-title' and text()='Comfort']/parent::div")

    # Número de teléfono
    phone_number_button = (By.CLASS_NAME, 'np-button')
    phone_number_field = (By.ID, 'phone')
    next_button = (By.XPATH, "//div[@class='number-picker open']//button[text()='Siguiente']")
    sms_code_field = (By.CSS_SELECTOR, '.np-input #code')
    confirm_button = (By.XPATH, "//div[@class='number-picker open']//button[text()='Confirmar']")
    phone_number_text = (By.CLASS_NAME, 'np-text')

    # Método de pago y tarjeta
    payment_method_button = (By.CLASS_NAME, 'pp-button')
    add_card_button = (By.CLASS_NAME, 'pp-plus-container')
    card_number_field = (By.ID, 'number')
    card_code_field = (By.CSS_SELECTOR, '#code.card-input')
    link_card_button = (By.XPATH, "//div[@class='pp-buttons']/button[text()='Agregar']")
    card_checkbox = (By.ID, 'card-1')
    close_payment_method_button = (By.CSS_SELECTOR, '.payment-picker.open .section.active .section-close')
    payment_method_value_text = (By.CLASS_NAME, 'pp-value-text')

    # Mensaje y requisitos del pedido
    message_for_driver_field = (By.ID, 'comment')
    blanket_and_tissues_slider = (By.XPATH, "//div[text()='Manta y pañuelos']/following-sibling::div"
                                            "//span[@class='slider round']")
    blanket_and_tissues_checkbox = (By.XPATH, "//div[text()='Manta y pañuelos']/following-sibling::div"
                                              "//input[@class='switch-input']")
    ice_cream_plus_button = (By.XPATH, "//div[text()='Helado']/following-sibling::div//div[@class='counter-plus']")
    ice_cream_counter_value = (By.XPATH, "//div[text()='Helado']/following-sibling::div//div[@class='counter-value']")

    # Pedido
    order_taxi_button = (By.CLASS_NAME, 'smart-button')
    order_modal_title = (By.CLASS_NAME, 'order-header-title')
    driver_car_number = (By.CSS_SELECTOR, '.order-number .number')
    driver_name = (By.XPATH, "//div[@class='order-btn-rating']/parent::div/following-sibling::div")

    def __init__(self, driver):
        self.driver = driver

    def wait_for_load_page(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.from_field))

    # Dirección
    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.wait_for_load_page()
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def click_request_taxi_button(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.request_taxi_button)).click()

    # Tarifas
    def click_comfort_tariff(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.comfort_tariff_card)).click()

    def is_comfort_tariff_selected(self):
        return 'active' in self.driver.find_element(*self.comfort_tariff_card).get_attribute('class').split()

    # Número de teléfono
    def click_phone_number_button(self):
        self.driver.find_element(*self.phone_number_button).click()

    def set_phone_number(self, phone_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.phone_number_field)).send_keys(phone_number)

    def click_next_button(self):
        self.driver.find_element(*self.next_button).click()

    def set_sms_code(self, sms_code):
        self.driver.find_element(*self.sms_code_field).send_keys(sms_code)

    def click_confirm_button(self):
        self.driver.find_element(*self.confirm_button).click()

    def add_phone_number(self, phone_number):
        self.click_phone_number_button()
        self.set_phone_number(phone_number)
        self.click_next_button()
        WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(self.sms_code_field))
        self.set_sms_code(retrieve_phone_code(self.driver))
        self.click_confirm_button()
        WebDriverWait(self.driver, 10).until(
            expected_conditions.text_to_be_present_in_element(self.phone_number_text, phone_number))

    def get_phone_number(self):
        return self.driver.find_element(*self.phone_number_text).text

    # Método de pago y tarjeta
    def click_payment_method_button(self):
        self.driver.find_element(*self.payment_method_button).click()

    def click_add_card_button(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(self.add_card_button)).click()

    def set_card_number(self, card_number):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.card_number_field)).send_keys(card_number)

    def set_card_code(self, card_code):
        card_code_input = self.driver.find_element(*self.card_code_field)
        card_code_input.send_keys(card_code)
        # El botón "Agregar" solo se activa cuando el campo CVV pierde el foco
        card_code_input.send_keys(Keys.TAB)

    def click_link_card_button(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(self.link_card_button)).click()

    def is_card_selected(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.presence_of_element_located(self.card_checkbox)).is_selected()

    def click_close_payment_method_button(self):
        self.driver.find_element(*self.close_payment_method_button).click()

    def add_credit_card(self, card_number, card_code):
        self.click_payment_method_button()
        self.click_add_card_button()
        self.set_card_number(card_number)
        self.set_card_code(card_code)
        self.click_link_card_button()

    def get_payment_method(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.payment_method_value_text)).text

    # Mensaje y requisitos del pedido
    def set_message_for_driver(self, message):
        self.driver.find_element(*self.message_for_driver_field).send_keys(message)

    def get_message_for_driver(self):
        return self.driver.find_element(*self.message_for_driver_field).get_property('value')

    def click_blanket_and_tissues_switch(self):
        WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.blanket_and_tissues_slider)).click()

    def is_blanket_and_tissues_selected(self):
        return self.driver.find_element(*self.blanket_and_tissues_checkbox).is_selected()

    def add_ice_creams(self, ice_cream_count):
        plus_button = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(self.ice_cream_plus_button))
        for _ in range(ice_cream_count):
            plus_button.click()

    def get_ice_cream_count(self):
        return int(self.driver.find_element(*self.ice_cream_counter_value).text)

    # Pedido
    def click_order_taxi_button(self):
        self.driver.find_element(*self.order_taxi_button).click()

    def get_order_modal_title(self):
        return WebDriverWait(self.driver, 10).until(
            expected_conditions.visibility_of_element_located(self.order_modal_title)).text

    def wait_for_driver_info(self):
        # La búsqueda tiene una cuenta regresiva de unos 40 segundos antes de mostrar al conductor
        WebDriverWait(self.driver, 60).until(expected_conditions.visibility_of_element_located(self.driver_car_number))

    def get_driver_car_number(self):
        return self.driver.find_element(*self.driver_car_number).text

    def get_driver_name(self):
        return self.driver.find_element(*self.driver_name).text


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # Se necesita el registro de performance habilitado para recuperar el código de confirmación del teléfono.
        # Selenium 4.10+ ya no acepta desired_capabilities: la misma capacidad se pasa con ChromeOptions.
        options = webdriver.ChromeOptions()
        options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
        cls.driver = webdriver.Chrome(options=options)

    def open_page_with_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.click_request_taxi_button()
        return routes_page

    def place_taxi_order(self):
        routes_page = self.open_page_with_route()
        routes_page.click_comfort_tariff()
        routes_page.add_phone_number(data.phone_number)
        routes_page.add_credit_card(data.card_number, data.card_code)
        routes_page.click_close_payment_method_button()
        routes_page.set_message_for_driver(data.message_for_driver)
        routes_page.click_order_taxi_button()
        return routes_page

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort_tariff(self):
        routes_page = self.open_page_with_route()
        routes_page.click_comfort_tariff()
        assert routes_page.is_comfort_tariff_selected()

    def test_set_phone_number(self):
        routes_page = self.open_page_with_route()
        routes_page.add_phone_number(data.phone_number)
        assert routes_page.get_phone_number() == data.phone_number

    def test_add_credit_card(self):
        routes_page = self.open_page_with_route()
        routes_page.add_credit_card(data.card_number, data.card_code)
        assert routes_page.is_card_selected()
        routes_page.click_close_payment_method_button()
        assert routes_page.get_payment_method() == 'Tarjeta'

    def test_set_message_for_driver(self):
        routes_page = self.open_page_with_route()
        routes_page.set_message_for_driver(data.message_for_driver)
        assert routes_page.get_message_for_driver() == data.message_for_driver

    def test_order_blanket_and_tissues(self):
        routes_page = self.open_page_with_route()
        routes_page.click_comfort_tariff()
        routes_page.click_blanket_and_tissues_switch()
        assert routes_page.is_blanket_and_tissues_selected()

    def test_order_two_ice_creams(self):
        routes_page = self.open_page_with_route()
        routes_page.click_comfort_tariff()
        routes_page.add_ice_creams(data.ice_cream_count)
        assert routes_page.get_ice_cream_count() == data.ice_cream_count

    def test_show_taxi_search_modal(self):
        routes_page = self.place_taxi_order()
        assert routes_page.get_order_modal_title() == 'Buscar automóvil'

    def test_show_driver_info(self):
        routes_page = self.place_taxi_order()
        routes_page.wait_for_driver_info()
        assert routes_page.get_order_modal_title().startswith('El conductor llegará')
        assert routes_page.get_driver_car_number() != ''
        assert routes_page.get_driver_name() != ''

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
