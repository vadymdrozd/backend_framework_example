import requests
import allure


class ApiClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, path="/", params=None, headers=None, cookies=None):
        url = f"{self.base_url}{path}"
        allure.dynamic.link(url)
        return requests.get(url=url, params=params, headers=headers, cookies=cookies)

    def post(self, path="/", json=None, cookies=None, files=None):
        url = f"{self.base_url}{path}"
        allure.dynamic.link(url)
        return requests.post(url=url, json=json, cookies=cookies, files=files)

    def patch(self, path="/", json=None, cookies=None):
        url = f"{self.base_url}{path}"
        allure.dynamic.link(url)
        return requests.patch(url=url, json=json, cookies=cookies)

    def delete(self, path="/", cookies=None, json=None):
        url = f"{self.base_url}{path}"
        allure.dynamic.link(url)
        return requests.delete(url=url, cookies=cookies, json=json)
