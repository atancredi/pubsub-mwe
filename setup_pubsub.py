from os import environ as env
from google.cloud import pubsub_v1
from dotenv import load_dotenv
load_dotenv()

def create_topic(project_id, topic_id):
    publisher = pubsub_v1.PublisherClient()

    topic_path = publisher.topic_path(project_id, topic_id)
    topic = publisher.create_topic(request={"name": topic_path})
    
    print(f"Created topic: {topic.name}")

def create_subscription(project_id: str, topic_id: str, subscription_id: str) -> None:
    """Create a new pull subscription on the given topic."""

    publisher = pubsub_v1.PublisherClient()
    subscriber = pubsub_v1.SubscriberClient()
    topic_path = publisher.topic_path(project_id, topic_id)
    subscription_path = subscriber.subscription_path(project_id, subscription_id)

    # Wrap the subscriber in a 'with' block to automatically call close() to
    # close the underlying gRPC channel when done.
    with subscriber:
        subscription = subscriber.create_subscription(
            request={"name": subscription_path, "topic": topic_path}
        )

    print(f"Subscription created: {subscription}")

if __name__ == "__main__":
    project_id = env.get("PROJECT_ID")
    topic_id = env.get("TOPIC_ID")
    subscription_id = env.get("SUBSCRIPTION_ID")
    create_topic(project_id, topic_id)
    create_subscription(project_id, topic_id, subscription_id)