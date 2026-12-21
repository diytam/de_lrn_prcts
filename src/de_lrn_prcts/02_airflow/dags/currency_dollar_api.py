import datetime
import xml.etree.ElementTree as ET

import requests
from airflow.sdk import dag, task

url = "https://cbr.ru/scripts/XML_daily.asp"


default_args = {
    "owner": "diytam",
    "retries": 3,
    "retry_delay": datetime.timedelta(minutes=5),
}


@dag(
    dag_id="currency_getting_from_api_dag",
    start_date=datetime.datetime(2026, 12, 20),
    schedule="@daily",
    default_args=default_args,
)
def currency_getting_from_api_dag():

    @task
    def get_status_conneting_api():
        return requests.get(url, timeout=10).status_code

    @task
    def get_dollar_value():
        response = requests.get(url=url, timeout=10)

        if response.status_code == 200:
            root = ET.fromstring(response.text)

            for elem in root:
                char_code = elem.find("CharCode").text

                if char_code == "USD":
                    return elem.find("Value").text

            return None
        return None

    status = get_status_conneting_api()
    dollar = get_dollar_value()


currency_getting_from_api_dag()
