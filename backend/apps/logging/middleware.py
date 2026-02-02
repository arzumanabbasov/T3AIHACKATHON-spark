import logging

from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger("django.request")


class LogRequestMiddleware(MiddlewareMixin):
    def process_response(self, request, response):
        if response.status_code == 400:
            try:
                response_data = response.data
            except ValueError:
                response_data = "Response content is not in JSON format."

            response_summary = str(response_data)
            if len(response_summary) > 100:
                response_summary = response_summary[:200] + "..."

            logger.warning(
                f"Bad request: {request.method} {request.path} - "
                f"Response: {response_summary}"
            )
        return response
