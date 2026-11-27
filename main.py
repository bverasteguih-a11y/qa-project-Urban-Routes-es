import data
from selenium import webdriver

from pages import UrbanRoutesPage


class TestUrbanRoutes:

    def setup_method(self):
        # Se necesita el registro de performance habilitado para recuperar el código de confirmación del teléfono.
        # Selenium 4.10+ ya no acepta desired_capabilities: la misma capacidad se pasa con ChromeOptions.
        options = webdriver.ChromeOptions()
        options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
        self.driver = webdriver.Chrome(options=options)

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

    def teardown_method(self):
        self.driver.quit()
