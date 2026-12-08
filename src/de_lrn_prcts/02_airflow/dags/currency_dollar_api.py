import xml.etree.ElementTree as ET
from datetime import datetime, timedelta

import requests
from airflow.sdk import dag, task

default_args = {"owner": "tam", "retries": 1, "retry_delay": timedelta(minutes=5)}


@dag(
    dag_id="currency_dollar_api",
    default_args=default_args,
    schedule="@hourly",
    start_date=datetime(2026, 12, 8),
    description="Get currency dollar from cbr.ru",
    tags=["currency", "api"],
)
def currency_api_dag():

    @task
    def get_currency_dollar() -> str:
        url = "https://cbr.ru/scripts/XML_daily.asp"
        content = requests.get(url)
        if content.status_code == 200:
            root = ET.fromstring(content.text)
            for child in root:
                code = child.find("CharCode").text
                if code == "USD":
                    value = child.find("Value").text
                    return value

    get_currency_dollar()


currency_api_dag()
