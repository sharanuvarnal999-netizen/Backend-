# core/exceptions.py

class APIException(Exception):
    def __init__(self, code: str, message: str, status_code: int = 400):
        self.code = code
        self.message = message
        self.status_code = status_code

    def to_dict(self):
        return {
            "error_code": self.code,
            "error_message": self.message
        }


class ProductSearchException(APIException):
    def __init__(self):
        super().__init__(
            code="PRODUCT_SEARCH_FAILED",
            message="Product search failed",
            status_code=500
        )


class IntentExtractionException(APIException):
    def __init__(self):
        super().__init__(
            code="INTENT_EXTRACTION_FAILED",
            message="Intent extraction failed",
            status_code=400
        )