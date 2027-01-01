from copy import deepcopy

from src.project_definition import (
    load_project_config,
    validate_trading_boundaries
)


def test_valid_configuration():

    config = load_project_config()

    assert validate_trading_boundaries(config) is True


def test_invalid_risk():

    config = deepcopy(load_project_config())

    config["trading_boundaries"]["risk_per_trade"] = 0.10

    try:
        validate_trading_boundaries(config)

    except ValueError:
        return

    raise AssertionError("Invalid risk was accepted.")


def test_leverage_prohibited():

    config = deepcopy(load_project_config())

    config["trading_boundaries"]["leverage_allowed"] = True

    try:
        validate_trading_boundaries(config)

    except ValueError:
        return

    raise AssertionError("Leverage was incorrectly accepted.")