class DatabaseConnection:

    def __enter__(self):
        print("Opening database connection")
        return self

    def execute(self, query: str):
        print(f"Executing query: {query}")

    def __exit__(self, exception_type, exception_value, traceback):
        print("Closing database connection")

        if exception_type is not None:
            print("An error occurred:", exception_value)

        # False means exceptions are not suppressed.
        return False


with DatabaseConnection() as database:
    database.execute("SELECT * FROM documents")