import requests
import streamlit as st

BASE_URL = "http://localhost:8000"

def get_headers():
    token = st.session_state.get("token")
    if token:
        return {"Authorization": f"Bearer {token}"}
    return {}

def api_get(endpoint):
    try:
        r = requests.get(f"{BASE_URL}{endpoint}", headers=get_headers())
        return r.json() if r.ok else None
    except Exception as e:
        st.error(f"Connection error: {e}")
        return None

def api_post(endpoint, data, auth=False):
    try:
        headers = get_headers()
        r = requests.post(f"{BASE_URL}{endpoint}", json=data, headers=headers)
        if r.status_code == 204:
            return {}, True
        return r.json(), r.ok
    except Exception as e:
        st.error(f"Connection error: {e}")
        return None, False

def api_post_form(endpoint, data):
    try:
        r = requests.post(f"{BASE_URL}{endpoint}", data=data)
        return r.json(), r.ok
    except Exception as e:
        st.error(f"Connection error: {e}")
        return None, False

def api_put(endpoint, data):
    try:
        r = requests.put(f"{BASE_URL}{endpoint}", json=data, headers=get_headers())
        if r.status_code == 204:
            return {}, True
        return r.json(), r.ok
    except Exception as e:
        st.error(f"Connection error: {e}")
        return None, False

def api_delete(endpoint):
    try:
        r = requests.delete(f"{BASE_URL}{endpoint}", headers=get_headers())
        return r.ok
    except Exception as e:
        st.error(f"Connection error: {e}")
        return False
