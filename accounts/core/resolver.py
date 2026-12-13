from accounts.core.exceptions import ProviderConfigurationError
from accounts.core.registry import PROVIDERS


class AuthResolver:
    @staticmethod
    def resolve(provider_name: str):
        provider_class = PROVIDERS.get(provider_name)
        if provider_class is None:
            raise ProviderConfigurationError(
                detail="The requested identity provider is not supported."
            )
        return provider_class()
