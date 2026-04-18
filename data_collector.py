import json

import requests


BASE_URL = "https://v2-api.obilet.com/api"
CLIENT_TOKEN = "JEcYcEMyantZV095WVc3G2JtVjNZbWx1"
DEFAULT_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Basic {CLIENT_TOKEN}",
}


def post_request(path, payload, timeout=30):
    response = requests.post(
        f"{BASE_URL}{path}",
        headers=DEFAULT_HEADERS,
        data=json.dumps(payload),
        timeout=timeout,
    )
    response.raise_for_status()
    body = response.json()

    if body.get("status") != "Success":
        raise RuntimeError(f"API error on {path}: {body.get('status')} | {body.get('message')}")

    return body["data"]


def get_session(timeout=30):
    payload = {
        "type": 2,
        "connection": {"ip-address": "127.0.0.1", "port": "443"},
        "application": {
            "version": "1.0.0.0",
            "equipment-id": "codex-bus-api",
            "channel": "API",
        },
    }
    data = post_request("/client/getsession", payload, timeout=timeout)
    return {
        "session_id": data["session-id"],
        "device_id": data["device-id"],
    }


def get_bus_locations(session, query=None, timeout=30):
    payload = {
        "device-session": {
            "session-id": session["session_id"],
            "device-id": session["device_id"],
        },
        "language": "tr-TR",
    }
    locations = post_request("/location/getbuslocations", payload, timeout=timeout)

    if not query:
        return locations

    query = query.casefold()
    filtered = []
    for item in locations:
        texts = [
            str(item.get("name", "")),
            str(item.get("long-name", "")),
            str(item.get("city-name", "")),
            str(item.get("seo-location-name", "")),
        ]
        if any(query in text.casefold() for text in texts):
            filtered.append(item)

    return filtered


def choose_location(locations, user_text):
    query = user_text.casefold()

    for item in locations:
        name = str(item.get("name", "")).casefold()
        long_name = str(item.get("long-name", "")).casefold()
        city_name = str(item.get("city-name", "")).casefold()
        if query == name or query == long_name or query == city_name:
            return item

    if locations:
        return locations[0]

    raise RuntimeError(f"Lokasyon bulunamadi: {user_text}")


def get_bus_journeys(session, origin_id, destination_id, departure_date, timeout=30):
    payload = {
        "device-session": {
            "session-id": session["session_id"],
            "device-id": session["device_id"],
        },
        "language": "tr-TR",
        "data": {
            "origin-id": origin_id,
            "destination-id": destination_id,
            "departure-date": departure_date,
        },
    }
    return post_request("/journey/getbusjourneys", payload, timeout=timeout)


def collect_data(origin_text, destination_text, departure_date, timeout=30):
    session = get_session(timeout=timeout)
    origin_candidates = get_bus_locations(session, origin_text, timeout=timeout)
    destination_candidates = get_bus_locations(session, destination_text, timeout=timeout)

    origin = choose_location(origin_candidates, origin_text)
    destination = choose_location(destination_candidates, destination_text)
    journeys = get_bus_journeys(
        session,
        origin_id=int(origin["id"]),
        destination_id=int(destination["id"]),
        departure_date=departure_date,
        timeout=timeout,
    )

    return {
        "session": session,
        "origin": origin,
        "destination": destination,
        "journeys": journeys,
    }
