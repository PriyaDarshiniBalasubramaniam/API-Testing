import json

from playwright.sync_api import sync_playwright


def test_load_booking_data():
    base_url = "https://restful-booker.herokuapp.com"

    with sync_playwright() as pr:
        request_context = pr.request.new_context()

        file = open("testData/post_request_booking_data.json", "r")
        request_body = json.load(file)

        response = request_context.post(url=f"{base_url}/booking",data=request_body)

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
