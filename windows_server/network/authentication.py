# import hmac
# import os


# AUTH_TOKEN_ENV = "BED_REMOTE_AUTH_TOKEN"


# class AuthenticationError(Exception):
#     pass


# class Authentication:

#     def __init__(self):
#         self.token = os.getenv(AUTH_TOKEN_ENV)

#         if not self.token:
#             raise AuthenticationError(
#                 f"{AUTH_TOKEN_ENV} environment variable is not set"
#             )

#     def verify(self, provided_token):
#         if not provided_token:
#             return False

#         return hmac.compare_digest(
#             self.token,
#             str(provided_token)
#         )

#     def require(self, provided_token):
#         if not self.verify(provided_token):
#             raise AuthenticationError(
#                 "Invalid authentication token"
#             )

import hmac

from config import get_auth_token


class AuthenticationError(Exception):
    pass


class Authentication:

    def __init__(self):

        self.token = get_auth_token()

        if not self.token:
            raise AuthenticationError(
                "Authentication token is not configured."
            )


    # ======================================================
    # Validate token
    # ======================================================

    def validate(self, provided_token):

        if not provided_token:
            return False

        return hmac.compare_digest(
            self.token,
            str(provided_token),
        )


    # ======================================================
    # Require valid authentication
    # ======================================================

    def require(self, provided_token):

        if not self.validate(
            provided_token
        ):

            raise AuthenticationError(
                "Invalid authentication token."
            )


    # ======================================================
    # Status
    # ======================================================

    @property
    def is_configured(self):

        return bool(self.token)