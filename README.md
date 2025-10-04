# kafka-playground

Kafkaの動作確認用リポジトリ

## クイックスタート

```bash
# Kafka クラスター、Kafka UI を起動
docker-compose -f docker/docker-compose.yml up -d

# Producer/Consumer コンテナも起動（対話的に使用）
docker-compose -f docker/docker-compose.yml up -d producer consumer

# Kafka UI にアクセス
# http://localhost:8080
```

## 構成

- **Kafka Cluster**: KRaft モード（3ブローカー）
- **Kafka UI**: Web管理画面 (http://localhost:8080)
- **Producer Container**: Python Producer + k6負荷テスト（対話的に使用）
- **Consumer Container**: Python Consumer（対話的に使用）
- **Kafka Tools**: 標準CLIツール + Terraform（IaCによるトピック管理）

## 使用方法

### Producer/Consumer の実行

```bash
# Producer コンテナに入る
docker exec -it kafka-producer bash
# コンテナ内で実行
python producer.py        # Python Producer
k6 run k6/producer.js    # k6 負荷テスト

# Consumer コンテナに入る
docker exec -it kafka-consumer bash
# コンテナ内で実行
python consumer.py       # Python Consumer
```

### Kafka 標準ツール

```bash
# Kafka 標準ツールを起動
docker-compose -f docker/docker-compose.yml --profile tools up -d kafka-tools

# トピック一覧
docker exec -it kafka-tools kafka-topics --list --bootstrap-server kafka-1:9092
```

### Terraform によるトピック管理

```bash
# kafka-tools コンテナに入る
docker exec -it kafka-tools bash

# Terraform 初期化（初回のみ）
terraform init

# トピックを作成/更新
terraform apply

# Terraform 設定ファイルはホストの terraform/ ディレクトリで編集可能
```

詳細は `CLAUDE.md` および `terraform/README.md` を参照してください。
