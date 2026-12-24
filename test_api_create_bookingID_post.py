# Test: Create Booking
# Request type: POST
# Request body: static (data is written directly inside code, not from json file)
# Note: In playwright.config.ts file, we add baseURL like this:
# baseURL: 'https://restful-booker.herokuapp.com'

from playwright.sync_api import sync_playwright

def test_create_booking():
    base_url = "https://restful-booker.herokuapp.com"

    with sync_playwright() as pr:
        request_context = pr.request.new_context()

        request_body = {
            "firstname": "Rio",
            "lastname": "Macau",
            "totalprice": 1500,
            "depositpaid": True,
            "bookingdates": {
            "checkin": "2026-12-05",
            "checkout": "2026-12-08"
            },
            "additionalneeds": "Breakfast"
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
