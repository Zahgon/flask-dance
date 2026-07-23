
import pytest

try:
    from betamax import Betamax
except ImportError:
    Betamax = None


@pytest.fixture
def betamax_record_flask_dance(app, flask_dance_sessions, request):
    pass
