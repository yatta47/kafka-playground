import { check } from 'k6';
import { Writer } from 'k6/x/kafka';

const KAFKA_BROKERS = __ENV.KAFKA_BROKERS || 'kafka-1:9092,kafka-2:9094,kafka-3:9095';
const TOPIC_NAME = __ENV.TOPIC_NAME || 'k6-test-topic';

const writer = new Writer({
  brokers: KAFKA_BROKERS.split(','),
  topic: TOPIC_NAME,
});

export const options = {
  stages: [
    { duration: '30s', target: 10 },  // Ramp up to 10 VUs
    { duration: '1m', target: 10 },   // Stay at 10 VUs
    { duration: '30s', target: 0 },   // Ramp down to 0 VUs
  ],
};

export default function () {
  const messages = [
    {
      key: `key-${__VU}-${__ITER}`,
      value: JSON.stringify({
        vu: __VU,
        iteration: __ITER,
        timestamp: new Date().toISOString(),
        message: `Load test message from VU ${__VU}, iteration ${__ITER}`,
      }),
    },
  ];

  const error = writer.produce({ messages: messages });
  check(error, {
    'Message sent successfully': (err) => err == undefined,
  });
}

export function teardown() {
  writer.close();
}
