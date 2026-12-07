import mysql.connector


class DatabaseConnection:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._connection = None
        return cls._instance

    def get_connection(self, **config):
        if self._connection is None or not self._connection.is_connected():
            self._connection = mysql.connector.connect(**config)
        return self._connection