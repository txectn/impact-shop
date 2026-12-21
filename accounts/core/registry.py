from accounts.core.providers.clerk import ClerkProvider
from accounts.core.providers.test import TestProvider

PROVIDERS = {
    "clerk": ClerkProvider,
    "test": TestProvider,
}
