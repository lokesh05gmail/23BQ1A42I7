import requests
import heapq
from datetime import datetime

# Authentication API
AUTH_URL = "http://4.224.186.213/evaluation-service/auth"

# Notifications API
NOTIFICATION_URL = "http://4.224.186.213/evaluation-service/notifications"

# Your credentials
AUTH_DATA = {
    "email": "lokeshyarlagadda05@gmail.com",
    "name": "yarlagadda lokesh",
    "rollNo": "23bq1a42i7",
    "accessCode": "QQdEYy",
    "clientID": "97eda68d-b916-4ca0-bfa9-2cb5730be639",
    "clientSecret": "VszWJdzmdwjGgtFa"
}

# Priority weights
WEIGHTS = {
    "Placement": 3,
    "Result": 2,
    "Event": 1
}


def get_access_token():
    """Generate a fresh access token"""

    response = requests.post(
        AUTH_URL,
        json=AUTH_DATA
    )

    print("Auth Status:", response.status_code)

    if response.status_code not in [200, 201]:
        print("Authentication Failed")
        print(response.text)
        return None

    data = response.json()

    print("Token generated successfully")

    return data.get("access_token")


def fetch_notifications(token):
    """Fetch notifications from API"""

    headers = {
        "Authorization": f"Bearer {token}"
    }

    response = requests.get(
        NOTIFICATION_URL,
        headers=headers
    )

    print("Notification Status:", response.status_code)

    if response.status_code != 200:
        print("Failed to fetch notifications")
        print(response.text)
        return []

    data = response.json()

    return data.get("notifications", [])


def calculate_score(notification):
    """Calculate priority score"""

    weight = WEIGHTS.get(
        notification["Type"],
        0
    )

    timestamp = datetime.strptime(
        notification["Timestamp"],
        "%Y-%m-%d %H:%M:%S"
    )

    recency = timestamp.timestamp()

    score = weight * 10000000000 + recency

    return score


def get_top_notifications(
        notifications,
        top_n=10):
    """Maintain Top 10 notifications using Min Heap"""

    heap = []

    for notification in notifications:

        score = calculate_score(notification)

        if len(heap) < top_n:

            heapq.heappush(
                heap,
                (score, notification)
            )

        else:

            if score > heap[0][0]:

                heapq.heapreplace(
                    heap,
                    (score, notification)
                )

    heap.sort(reverse=True)

    return [
        item[1]
        for item in heap
    ]


def display_notifications(notifications):
    """Display notifications"""

    print("\n")
    print("=" * 60)
    print("TOP 10 PRIORITY NOTIFICATIONS")
    print("=" * 60)

    for index, notification in enumerate(
            notifications,
            start=1):

        print(f"\n{index}")

        print(
            "ID:",
            notification["ID"]
        )

        print(
            "Type:",
            notification["Type"]
        )

        print(
            "Message:",
            notification["Message"]
        )

        print(
            "Timestamp:",
            notification["Timestamp"]
        )

        print("-" * 60)


def main():

    token = get_access_token()

    if not token:
        return

    notifications = fetch_notifications(
        token
    )

    if not notifications:
        return

    top_notifications = get_top_notifications(
        notifications,
        10
    )

    display_notifications(
        top_notifications
    )


if __name__ == "__main__":
    main()