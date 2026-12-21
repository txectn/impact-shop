from rest_framework.exceptions import APIException, PermissionDenied


class ResourceOwnershipError(PermissionDenied):
    default_detail = "You do not have permission to access or modify another user's resource."
    default_code = "resource_ownership_error"


class ProviderAuthenticationError(APIException):
    status_code = 401
    default_detail = "The identity provider token is invalid."
    default_code = "provider_authentication_failed"


class ProviderConfigurationError(APIException):
    status_code = 503
    default_detail = "Identity provider authentication is not configured."
    default_code = "provider_not_configured"


class ProviderUnavailableError(APIException):
    status_code = 503
    default_detail = "The identity provider could not be reached."
    default_code = "provider_unavailable"


class IdentityConflictError(APIException):
    status_code = 409
    default_detail = "This identity conflicts with an existing account."
    default_code = "identity_conflict"


class InvalidRefreshToken(APIException):
    status_code = 401
    default_detail = "The refresh token is invalid or has expired."
    default_code = "invalid_refresh_token"
