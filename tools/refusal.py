"""A refusal is the site's answer, and the tool takes it (the owner's ruling, 30 November 2026; notes/decisions.md).

Call stop_if_refused(e) first in any `except` around a request, so that a retry or a loop over pages cannot carry on
asking a site that has said no.
"""
import sys

REFUSED = (401, 403, 429)


def stop_if_refused(e):
    code = getattr(e, "code", None)
    if code in REFUSED:
        sys.exit(f"refused by the site (HTTP {code}): stopping here. Do not retry or work around it.")
