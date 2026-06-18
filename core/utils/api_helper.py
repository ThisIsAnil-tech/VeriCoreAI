from typing import Dict, Any, Optional
import requests
from requests import Response
from core.utils.logger import log

class APIHelper:
    """
    Wrapper around requests library to perform API assertions, status validations,
    and seed data directly from database/API endpoints.
    """
    def __init__(self, base_url: str, default_headers: Optional[Dict[str, str]] = None):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        if default_headers:
            self.session.headers.update(default_headers)

    def _resolve_url(self, endpoint: str) -> str:
        if endpoint.startswith("http://") or endpoint.startswith("https://"):
            return endpoint
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        url = self._resolve_url(endpoint)
        log.info(f"API GET request to: {url} | Params: {params}")
        try:
            response = self.session.get(url, params=params, **kwargs)
            log.info(f"API GET response code: {response.status_code}")
            return response
        except requests.RequestException as e:
            log.error(f"API GET failed: {e}")
            raise

    def post(self, endpoint: str, json_data: Optional[Dict[str, Any]] = None, data: Optional[Any] = None, **kwargs) -> Response:
        url = self._resolve_url(endpoint)
        log.info(f"API POST request to: {url} | Payload: {json_data or data}")
        try:
            response = self.session.post(url, json=json_data, data=data, **kwargs)
            log.info(f"API POST response code: {response.status_code}")
            return response
        except requests.RequestException as e:
            log.error(f"API POST failed: {e}")
            raise

    def put(self, endpoint: str, json_data: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        url = self._resolve_url(endpoint)
        log.info(f"API PUT request to: {url} | Payload: {json_data}")
        try:
            response = self.session.put(url, json=json_data, **kwargs)
            log.info(f"API PUT response code: {response.status_code}")
            return response
        except requests.RequestException as e:
            log.error(f"API PUT failed: {e}")
            raise

    def delete(self, endpoint: str, **kwargs) -> Response:
        url = self._resolve_url(endpoint)
        log.info(f"API DELETE request to: {url}")
        try:
            response = self.session.delete(url, **kwargs)
            log.info(f"API DELETE response code: {response.status_code}")
            return response
        except requests.RequestException as e:
            log.error(f"API DELETE failed: {e}")
            raise
