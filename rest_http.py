import requests
import json
import logging
from requests.auth import HTTPBasicAuth

ONOS_USER = "onos"
ONOS_PASS = "rocks"

def get_rest(url):  # function GET, tujuannya untuk mengambil data input
    try:
        req = requests.get(url, auth=HTTPBasicAuth(ONOS_USER, ONOS_PASS))
        return req.json()
    except IOError as m:
        logging.error(m)
        return ""

def del_rest(url):  # function DELETE, tujuannya untuk menghapus data yang ada pada JSON yang telah di POST
    try:
        req = requests.delete(url, auth=HTTPBasicAuth(ONOS_USER, ONOS_PASS))
        return req
    except IOError as m:
        logging.error(m)
        return ""

def post_rest(url, json_data):  # function POST, tujuannya untuk POST data ke API
    try:
        headers = {'content-type': 'application/json'}
        req = requests.post(
            url,
            data=json.dumps(json_data),
            headers=headers,
            auth=HTTPBasicAuth(ONOS_USER, ONOS_PASS)
        )
        return req
    except IOError as m:
        logging.error(m)
        return ""
