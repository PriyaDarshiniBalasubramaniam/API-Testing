from playwright.sync_api import sync_playwright
from utilities.random_data_util import RandomDataUtil
from datetime import datetime,timedelta
import faker

def test_create_booking():
    randomData = RandomDataUtil()
    base_url = "https://restful-booker.herokuapp.com"

    with sync_playwright() as pr:
        request_context = pr.request.new_context()

        first_name = randomData.get_first_name()
        last_name = randomData.get_last_name()
        total_price = int(randomData.get_random_numeric(3))
        deposit_paid = randomData.get_random_boolean()
        checkin_date = datetime.now().strftime("%Y-%m-%d")
        checkout_date = (datetime.now() + timedelta(days=3)).strftime("%Y-%m-%d")
        additional_needs = randomData.get_random_alphanumeric(6)


        request_body = {
            "firstname": first_name,
            "lastname": last_name,
            "totalprice": total_price,
            "depositpaid": deposit_paid,

            "bookingdates": {
            "checkin": checkin_date,
            "checkout": checkout_date
            },
            "additionalneeds": additional_needs
        }

        response = request_context.post(url = f"{base_url}/booking", data=request_body) #end-point url in formatted string

        assert response.ok

        assert response.status == 200

        response_body = response.json()
        print("Response Body: ", response_body)

        assert "bookingid" in response_body
        assert "booking" in response_body

        booking = response_body["booking"]
        assert booking["firstname"] == request_body["firstname"]
        assert booking["lastname"] == request_body["lastname"]
        assert booking["totalprice"] == request_body["totalprice"]
        assert booking["depositpaid"] == request_body["depositpaid"]
        assert booking["bookingdates"]["checkin"] == request_body["bookingdates"]["checkin"]
        assert booking["bookingdates"]["checkout"] == request_body["bookingdates"]["checkout"]
        assert booking["additionalneeds"] == request_body["additionalneeds"]

        request_context.dispose()
