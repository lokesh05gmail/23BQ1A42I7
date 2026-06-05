from datetime import datetime


def log_message(message):
    current_time = datetime.now()

    print(
        f"[{current_time.strftime('%Y-%m-%d %H:%M:%S')}] {message}"
    )