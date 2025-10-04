#!/usr/bin/env python3
import os
import json
import time
from datetime import datetime
from kafka import KafkaProducer

# Kafka設定
KAFKA_BROKERS = os.getenv('KAFKA_BROKERS', 'kafka-1:9092,kafka-2:9094,kafka-3:9095')
TOPIC_NAME = os.getenv('TOPIC_NAME', 'test-topic')
INTERVAL = int(os.getenv('INTERVAL', '5'))  # 秒単位

def create_producer():
    """Kafkaプロデューサーを作成"""
    return KafkaProducer(
        bootstrap_servers=KAFKA_BROKERS.split(','),
        value_serializer=lambda v: json.dumps(v).encode('utf-8'),
        key_serializer=lambda k: k.encode('utf-8') if k else None
    )

def main():
    print(f"Starting producer...")
    print(f"Kafka Brokers: {KAFKA_BROKERS}")
    print(f"Topic: {TOPIC_NAME}")
    print(f"Interval: {INTERVAL}s")

    producer = create_producer()
    counter = 0

    try:
        while True:
            counter += 1
            timestamp = datetime.now().isoformat()

            message = {
                'id': counter,
                'timestamp': timestamp,
                'message': f'Hello from producer! Count: {counter}'
            }

            # メッセージ送信
            future = producer.send(
                TOPIC_NAME,
                key=f'key-{counter}',
                value=message
            )

            # 送信完了を待つ
            record_metadata = future.get(timeout=10)

            print(f"[{timestamp}] Sent message {counter} to partition {record_metadata.partition} at offset {record_metadata.offset}")

            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print("\nShutting down producer...")
    finally:
        producer.close()

if __name__ == '__main__':
    main()
