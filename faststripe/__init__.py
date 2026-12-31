"""Fastest way to use the Stripe API in python

FastStripe is an async-first Python client generated from Stripe's OpenAPI spec, with dot-access `StripeObject` responses, sequential `.pages()` pagination, and webhook signature verification. Pass `sync=True` to `StripeApi` for blocking calls."""


from .core import *

