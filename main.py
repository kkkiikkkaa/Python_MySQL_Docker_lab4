import time
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.exc import OperationalError

DB_USER = "my_user"
DB_PASSWORD = "my_password"
DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "my_database"

DATABASE_URL = (
    f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

MAX_RETRIES = 10
DELAY_SECONDS = 10


def connect_with_retry():
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            engine = create_engine(DATABASE_URL)
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            print(f"Підключення успішне. Спроба {attempt}.")
            return engine
        except OperationalError as error:
            print(
                f"База ще не готова. Спроба {attempt}/{MAX_RETRIES}. "
                f"Повтор через {DELAY_SECONDS} секунд..."
            )
            print(f"Помилка: {error}")
            time.sleep(DELAY_SECONDS)

    raise Exception("Не вдалося підключитися до бази даних після кількох спроб.")


def main():
    engine = connect_with_retry()
    query = "SELECT * FROM titanic"
    df = pd.read_sql(query, engine)

    print("\nПерші 5 рядків:")
    print(df.head())

    print("\nРозмір таблиці:")
    print(df.shape)

    print("\nПовний DataFrame:")
    print(df)


if __name__ == "__main__":
    main()