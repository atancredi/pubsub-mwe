# pubsub-mwe

Convenient and ready-to-use code for testing a local PubSub environment (emulator-based).

It implements code from [googleapis/python-pubsub](https://github.com/googleapis/python-pubsub)


## Setup PubSub emulator and test environment

`docker pull google/cloud-sdk:emulators`

`docker run --rm -p 8085:8085 google/cloud-sdk:emulators /bin/bash -c "gcloud beta emulators pubsub start --project=some-project-id --host-port='0.0.0.0:8085'"`

## Install requirements in a python env
`pip install -r requirements.txt`

## Required env variables
Add these env variables in a '.env' file in the root folder.
```
PROJECT_ID=
TOPIC_ID=
SUBSCRIPTION_ID=
```

## Usage

0. Set environment variable in the shell with `export PUBSUB_EMULATOR_HOST=localhost:8085`
1. Run `setup_pubsub.py` to set up topics and subscriptions
2. Run `client.py` to listen to the pull subscription
3. Run `publisher.py` to publish some test messages to the topic.

