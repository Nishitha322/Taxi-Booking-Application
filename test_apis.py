import urllib.request
import json
import sys

BASE_URL = 'http://127.0.0.1:8000'

def make_request(path, method='GET', data=None):
    url = f"{BASE_URL}{path}"
    headers = {'Content-Type': 'application/json'}
    req_data = None
    
    if data:
        req_data = json.dumps(data).encode('utf-8')
        
    req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req) as res:
            res_body = res.read().decode('utf-8')
            if res_body:
                return res.status, json.loads(res_body)
            return res.status, {}
    except urllib.error.HTTPError as e:
        err_body = e.read().decode('utf-8')
        print(f"HTTP Error {e.code} on {method} {path}: {err_body}")
        return e.code, err_body
    except urllib.error.URLError as e:
        print(f"Connection failed: {e.reason}. Is the Django server running on port 8000?")
        sys.exit(1)

def run_tests():
    print("==================================================")
    print("          CABGO AUTOMATED API TESTING             ")
    print("==================================================")

    # ------------------ 1. Test Customer CRUD ------------------
    print("\n[+] Testing Customer CRUD APIs...")
    
    # ADD
    cust_data = {
        "full_name": "Test Customer",
        "email": "testcust@example.com",
        "phone": "1234567890",
        "address": "Hyderabad Test",
        "password": "pass123"
    }
    status, res = make_request("/customers/add/", "POST", cust_data)
    assert status == 201, f"Failed Customer Add: {status}"
    cust_id = res['customer_id']
    print(f"  -> Added Customer ID: {cust_id} (Status: {status})")

    # LIST
    status, res = make_request("/customers/", "GET")
    assert status == 200, f"Failed Customer List: {status}"
    assert any(c['customer_id'] == cust_id for c in res), "Created customer not in list"
    print(f"  -> Listed Customers successfully (Count: {len(res)}) (Status: {status})")

    # UPDATE
    update_data = {"full_name": "Test Customer Updated"}
    status, res = make_request(f"/customers/update/{cust_id}/", "PUT", update_data)
    assert status == 200, f"Failed Customer Update: {status}"
    assert res['full_name'] == "Test Customer Updated", "Customer name not updated"
    print(f"  -> Updated Customer successfully (Status: {status})")

    # DELETE
    status, res = make_request(f"/customers/delete/{cust_id}/", "DELETE")
    assert status == 200, f"Failed Customer Delete: {status}"
    print(f"  -> Deleted Customer successfully (Status: {status})")


    # ------------------ 2. Test Driver CRUD ------------------
    print("\n[+] Testing Driver CRUD APIs...")
    
    # ADD
    driver_data = {
        "driver_name": "Test Driver",
        "email": "testdriver@example.com",
        "phone": "9999988888",
        "license_number": "LIC999999",
        "experience": 4,
        "availability": "Available",
        "password": "driverpass"
    }
    status, res = make_request("/drivers/add/", "POST", driver_data)
    assert status == 201, f"Failed Driver Add: {status}"
    driver_id = res['driver_id']
    print(f"  -> Added Driver ID: {driver_id} (Status: {status})")

    # LIST
    status, res = make_request("/drivers/", "GET")
    assert status == 200, f"Failed Driver List: {status}"
    assert any(d['driver_id'] == driver_id for d in res), "Created driver not in list"
    print(f"  -> Listed Drivers successfully (Count: {len(res)}) (Status: {status})")

    # UPDATE
    update_data = {"availability": "Busy"}
    status, res = make_request(f"/drivers/update/{driver_id}/", "PUT", update_data)
    assert status == 200, f"Failed Driver Update: {status}"
    assert res['availability'] == "Busy", "Driver availability not updated"
    print(f"  -> Updated Driver successfully (Status: {status})")

    # DELETE
    status, res = make_request(f"/drivers/delete/{driver_id}/", "DELETE")
    assert status == 200, f"Failed Driver Delete: {status}"
    print(f"  -> Deleted Driver successfully (Status: {status})")


    # ------------------ 3. Test Vehicle CRUD ------------------
    print("\n[+] Testing Vehicle CRUD APIs...")
    
    # ADD
    vehicle_data = {
        "driver_name": "Ramesh Kumar",
        "vehicle_type": "SUV",
        "vehicle_number": "TS09AA9999",
        "seating_capacity": 6,
        "model": "Toyota Innova"
    }
    status, res = make_request("/vehicles/add/", "POST", vehicle_data)
    assert status == 201, f"Failed Vehicle Add: {status}"
    vehicle_id = res['vehicle_id']
    print(f"  -> Added Vehicle ID: {vehicle_id} (Status: {status})")

    # LIST
    status, res = make_request("/vehicles/", "GET")
    assert status == 200, f"Failed Vehicle List: {status}"
    assert any(v['vehicle_id'] == vehicle_id for v in res), "Created vehicle not in list"
    print(f"  -> Listed Vehicles successfully (Count: {len(res)}) (Status: {status})")

    # UPDATE
    update_data = {"model": "Toyota Innova Crysta"}
    status, res = make_request(f"/vehicles/update/{vehicle_id}/", "PUT", update_data)
    assert status == 200, f"Failed Vehicle Update: {status}"
    assert res['model'] == "Toyota Innova Crysta", "Vehicle model not updated"
    print(f"  -> Updated Vehicle successfully (Status: {status})")

    # DELETE
    status, res = make_request(f"/vehicles/delete/{vehicle_id}/", "DELETE")
    assert status == 200, f"Failed Vehicle Delete: {status}"
    print(f"  -> Deleted Vehicle successfully (Status: {status})")


    # ------------------ 4. Test Ride Booking CRUD ------------------
    print("\n[+] Testing Ride Booking CRUD APIs...")
    
    # ADD
    booking_data = {
        "customer_name": "Rahul Sharma",
        "driver_name": "Ramesh Kumar",
        "pickup_location": "Secunderabad",
        "drop_location": "Hitech City",
        "booking_date": "2026-07-20",
        "fare": 450,
        "ride_status": "Requested"
    }
    status, res = make_request("/bookings/add/", "POST", booking_data)
    assert status == 201, f"Failed Booking Add: {status}"
    booking_id = res['booking_id']
    print(f"  -> Added Booking ID: {booking_id} (Status: {status})")

    # LIST
    status, res = make_request("/bookings/", "GET")
    assert status == 200, f"Failed Booking List: {status}"
    assert any(b['booking_id'] == booking_id for b in res), "Created booking not in list"
    print(f"  -> Listed Bookings successfully (Count: {len(res)}) (Status: {status})")

    # UPDATE
    update_data = {"ride_status": "Accepted"}
    status, res = make_request(f"/bookings/update/{booking_id}/", "PUT", update_data)
    assert status == 200, f"Failed Booking Update: {status}"
    assert res['ride_status'] == "Accepted", "Booking status not updated"
    print(f"  -> Updated Booking successfully (Status: {status})")

    # DELETE
    status, res = make_request(f"/bookings/delete/{booking_id}/", "DELETE")
    assert status == 200, f"Failed Booking Delete: {status}"
    print(f"  -> Deleted Booking successfully (Status: {status})")


    # ------------------ 5. Test Payment CRUD ------------------
    print("\n[+] Testing Payment CRUD APIs...")
    
    # ADD
    payment_data = {
        "booking_id": 401,
        "customer_name": "Rahul Sharma",
        "amount": 350,
        "payment_method": "Debit Card",
        "payment_status": "Pending",
        "transaction_id": "TXNTEST12345",
        "payment_date": "2026-07-17"
    }
    status, res = make_request("/payments/add/", "POST", payment_data)
    assert status == 201, f"Failed Payment Add: {status}"
    payment_id = res['payment_id']
    print(f"  -> Added Payment ID: {payment_id} (Status: {status})")

    # LIST
    status, res = make_request("/payments/", "GET")
    assert status == 200, f"Failed Payment List: {status}"
    assert any(p['payment_id'] == payment_id for p in res), "Created payment not in list"
    print(f"  -> Listed Payments successfully (Count: {len(res)}) (Status: {status})")

    # UPDATE
    update_data = {"payment_status": "Success"}
    status, res = make_request(f"/payments/update/{payment_id}/", "PUT", update_data)
    assert status == 200, f"Failed Payment Update: {status}"
    assert res['payment_status'] == "Success", "Payment status not updated"
    print(f"  -> Updated Payment successfully (Status: {status})")

    # DELETE
    status, res = make_request(f"/payments/delete/{payment_id}/", "DELETE")
    assert status == 200, f"Failed Payment Delete: {status}"
    print(f"  -> Deleted Payment successfully (Status: {status})")

    print("\n==================================================")
    print("  * ALL 20 API CRUD TESTS PASSED SUCCESSFULLY!   ")
    print("==================================================")

if __name__ == '__main__':
    run_tests()
