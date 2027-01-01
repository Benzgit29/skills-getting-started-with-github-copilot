import json
from pathlib import Path


CONFIG_PATH = (
    Path(__file__).resolve().parent.parent
    / "config"
    / "project_config.json"
)


def load_project_config():
    """Load project configuration from JSON."""

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        config = json.load(file)

    return config


def validate_trading_boundaries(config):
    """Validate essential trading boundaries."""

    boundaries = config["trading_boundaries"]

    if boundaries["initial_capital"] <= 0:
        raise ValueError("Initial capital must be positive.")

    if not 0 < boundaries["risk_per_trade"] <= 0.01:
        raise ValueError("Risk per trade must be between 0% and 1%.")

    if not 0 < boundaries["maximum_daily_loss"] <= 0.05:
        raise ValueError("Maximum daily loss must be between 0% and 5%.")

    if boundaries["leverage_allowed"] is not False:
        raise ValueError("Leverage is prohibited.")

    if boundaries["short_selling_allowed"] is not False:
        raise ValueError("Short selling is prohibited.")

    if boundaries["trading_mode"] != "PAPER":
        raise ValueError("Only paper trading is permitted.")

    if boundaries["shariah_compliant_only"] is not True:
        raise ValueError("Shariah compliance is required.")

    return True


def display_project_summary(config):
    """Display project mission and trading boundaries."""

    project = config["project"]
    boundaries = config["trading_boundaries"]
    criteria = config["success_criteria"]

    print("\n=== SS ALPHA TECHNOLOGIES ===")

    print(f"Project: {project['name']}")
    print(f"Owner: {project['owner']}")
    print(f"Mission: {project['mission']}")

    print("\n=== TRADING BOUNDARIES ===")

    print(f"Capital: {boundaries['currency']} "
          f"{boundaries['initial_capital']:,.2f}")

    print(f"Risk per trade: "
          f"{boundaries['risk_per_trade']:.0%}")

    print(f"Maximum daily loss: "
          f"{boundaries['maximum_daily_loss']:.0%}")

    print(f"Trading mode: {boundaries['trading_mode']}")

    print("\n=== SUCCESS CRITERIA ===")

    for criterion, completed in criteria.items():
        status = "PASS" if completed else "PENDING"
        print(f"{criterion}: {status}")


def main():
    config = load_project_config()

    validate_trading_boundaries(config)

    display_project_summary(config)

    print("\nProject configuration validated successfully.")


if __name__ == "__main__":
    main()