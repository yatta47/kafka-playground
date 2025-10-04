#!/usr/bin/env python3
import os
import json
from kafka import KafkaConsumer

# Kafka設定
KAFKA_BROKERS = os.getenv('KAFKA_BROKERS', 'kafka-1:9092,kafka-2:9094,kafka-3:9095')
TOPIC_NAME = os.getenv('TOPIC_NAME', 'test-topic')
GROUP_ID = os.getenv('GROUP_ID', 'test-consumer-group')
AUTO_OFFSET_RESET = os.getenv('AUTO_OFFSET_RESET', 'earliest')  # earliest or latest

def create_consumer():
    """Kafkaコンシューマーを作成"""
    return KafkaConsumer(
        TOPIC_NAME,
        bootstrap_servers=KAFKA_BROKERS.split(','),
        auto_offset_reset=AUTO_OFFSET_RESET,
        enable_auto_commit=True,
        group_id=GROUP_ID,
        value_deserializer=lambda m: json.loads(m.decode('utf-8')),
        key_deserializer=lambda k: k.decode('utf-8') if k else None
    )

def main():
    print(f"Starting consumer...")
    print(f"Kafka Brokers: {KAFKA_BROKERS}")
    print(f"Topic: {TOPIC_NAME}")
    print(f"Group ID: {GROUP_ID}")
    print(f"Auto Offset Reset: {AUTO_OFFSET_RESET}")
    print(f"Waiting for messages...\n")

    consumer = create_consumer()

    try:
        for message in consumer:
            print(f"Received message:")
            print(f"  Topic: {message.topic}")
            print(f"  Partition: {message.partition}")
            print(f"  Offset: {message.offset}")
            print(f"  Key: {message.key}")
            print(f"  Value: {message.value}")
            print(f"  Timestamp: {message.timestamp}")
            print("-" * 50)

    except KeyboardInterrupt:
        print("\nShutting down consumer...")
    finally:
        consumer.close()

if __name__ == '__main__':
    main()
