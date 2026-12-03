import json
import logging
import allure
import requests

logger = logging.getLogger(__name__)


class ReqResClient:
    def __init__(self, base_url: str = "https://reqres.in/api"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (QA-Automation-Framework)",
            "x-api-key": "reqres-free-v1"
        })

    def _send_request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        step_title = f"{method.upper()} {endpoint}"

        with allure.step(step_title):
            logger.info(f"Отправка запроса: {method.upper()} {url}")
            if "json" in kwargs and kwargs["json"] is not None:
                allure.attach(
                    json.dumps(kwargs["json"], indent=2, ensure_ascii=False),
                    name="Request Body",
                    attachment_type=allure.attachment_type.JSON,
                )

            response = self.session.request(method=method, url=url, **kwargs)
            logger.info(f"Получен ответ: статус {response.status_code}")

            allure.attach(
                str(response.status_code),
                name="Response Status Code",
                attachment_type=allure.attachment_type.TEXT,
            )
            if response.text:
                try:
                    formatted_body = json.dumps(response.json(), indent=2, ensure_ascii=False)
                    att_type = allure.attachment_type.JSON
                except ValueError:
                    formatted_body = response.text
                    att_type = allure.attachment_type.TEXT

                allure.attach(formatted_body, name="Response Body", attachment_type=att_type)

            return response

    def get(self, endpoint: str, params: dict = None) -> requests.Response:
        return self._send_request("GET", endpoint, params=params)

    def post(self, endpoint: str, json: dict = None) -> requests.Response:
        return self._send_request("POST", endpoint, json=json)

    def put(self, endpoint: str, json: dict = None) -> requests.Response:
        return self._send_request("PUT", endpoint, json=json)

    def patch(self, endpoint: str, json: dict = None) -> requests.Response:
        return self._send_request("PATCH", endpoint, json=json)

    def delete(self, endpoint: str) -> requests.Response:
        return self._send_request("DELETE", endpoint)
