# k6 Kafka Load Testing

このディレクトリには、Kafka負荷テスト用のk6スクリプトが含まれています。

## 使い方

### 基本的な実行

```bash
# k6コンテナをビルド（初回のみ）
docker-compose --profile tools build k6

# 負荷テスト実行
docker-compose --profile tools run --rm k6 run /scripts/producer.js
```

### カスタム設定

```bash
# トピック名を指定
docker-compose --profile tools run --rm -e TOPIC_NAME=my-topic k6 run /scripts/producer.js

# VUとdurationをオーバーライド
docker-compose --profile tools run --rm k6 run --vus 50 --duration 5m /scripts/producer.js
```

## スクリプトの内容

`producer.js`はデフォルトで以下の負荷パターンを実行します：

1. 30秒かけて10 VUsまでランプアップ
2. 1分間10 VUsを維持
3. 30秒かけて0 VUsまでランプダウン

各VU（Virtual User）は以下のメッセージを送信します：
- Key: `key-{VU番号}-{イテレーション番号}`
- Value: JSON形式のメッセージ（VU番号、イテレーション、タイムスタンプを含む）

## カスタムスクリプト作成

このディレクトリに新しいJSファイルを作成することで、独自の負荷テストシナリオを作成できます。

```javascript
import { Writer } from 'k6/x/kafka';

const writer = new Writer({
  brokers: ['kafka-1:9092', 'kafka-2:9094', 'kafka-3:9095'],
  topic: 'your-topic',
});

export default function () {
  // Your test logic here
}
```

## 環境変数

- `KAFKA_BROKERS`: Kafkaブローカーのアドレス（カンマ区切り）
- `TOPIC_NAME`: メッセージ送信先のトピック名
