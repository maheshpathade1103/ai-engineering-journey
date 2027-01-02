class ConfigurationError(Exception):
    pass


def load_configuration(filename: str):

    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    except OSError as error:
        raise ConfigurationError(
            f"Unable to load configuration: {filename}"
        ) from error


try:
    configuration = load_configuration("missing_config.json")

except ConfigurationError as error:
    print("Application error:", error)

    print("Original cause:", error.__cause__)