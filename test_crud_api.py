from playwright.sync_api import sync_playwright
import json
import pytest

base_url = "https://restful-booker.herokuapp.com"

booking_id = None
token = None

def read_json(file_path):
    file = open(file_path, "r")
    return json.load(file)

@pytest.fixture(scope="session")
def request_context():
    with sync_playwright() as gr:
        context = gr.request.new_context()
        yield context
        context.dispose()

def test_create_booking(request_context):
    request_body = read_json("testData/post_request_booking_data.json")

    response = request_context.post(url=f"{base_url}/booking", data=request_body)

    assert response.ok, "POST request failed with status code: {}".format(response.status)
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

    global booking_id
    booking_id = response_body["bookingid"]

    print("POST HTTP method executed successfully...")
    print()
    print()

def test_get_booking_by_id(request_context):
    request_body = read_json("testData/post_request_booking_data.json")

    response = request_context.get(url=f"{base_url}/booking/{booking_id}")

    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print(f"Booking details fetched by ID {booking_id}", response_body)

    assert "firstname" in response_body
    assert "lastname" in response_body

    assert response_body["firstname"] == request_body["firstname"]
    assert response_body["lastname"] == request_body["lastname"]
    assert response_body["totalprice"] == request_body["totalprice"]
    assert response_body["depositpaid"] == request_body["depositpaid"]
    assert response_body["bookingdates"]["checkin"] == request_body["bookingdates"]["checkin"]
    assert response_body["bookingdates"]["checkout"] == request_body["bookingdates"]["checkout"]
    assert response_body["additionalneeds"] == request_body["additionalneeds"]
    print("GET HTTP method executed successfully...")
    print()
    print()

def test_create_token(request_context):
    request_body = read_json("testData/post_create_token.json")

    response = request_context.post(url=f"{base_url}/auth", data=request_body)

    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print("Token creation response: ", response_body)

    assert "token" in response_body

    global token
    token = response_body["token"]
    assert len(token) > 5 #to check - token is not empty,it is real token
    print("Token generated successfully...")
    print()
    print()

def test_update_booking(request_context):
    request_body = read_json("testData/put_request_booking_data.json")
    response = request_context.put(url=f"{base_url}/booking/{booking_id}", data=request_body,
                                   headers={"Cookie":f"token={token}"})
    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print(f"Update response for booking id is {booking_id}","Response Body: ", response_body)

    assert response_body["firstname"] == request_body["firstname"]
    assert response_body["lastname"] == request_body["lastname"]
    assert response_body["totalprice"] == request_body["totalprice"]
    assert response_body["depositpaid"] == request_body["depositpaid"]
    assert response_body["bookingdates"]["checkin"] == request_body["bookingdates"]["checkin"]
    assert response_body["bookingdates"]["checkout"] == request_body["bookingdates"]["checkout"]
    assert response_body["additionalneeds"] == request_body["additionalneeds"]
    print("PUT HTTP method executed successfully...")
    print()
    print()

def test_delete_booking(request_context):
    response = request_context.delete(url=f"{base_url}/booking/{booking_id}",
                                   headers={"Cookie": f"token={token}"})
    assert response.status == 201
    print(f"Booking deleted successfully -->ID {booking_id}")






