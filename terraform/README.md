# Kafka Topic Management with Terraform

このディレクトリには、Terraform を使用して Kafka トピックを管理するための設定ファイルが含まれています。

## 使い方

### 1. kafka-tools コンテナに接続

```bash
docker exec -it kafka-tools bash
```

### 2. Terraform の初期化

```bash
terraform init
```

### 3. 変更内容の確認

```bash
terraform plan
```

### 4. 変更の適用

```bash
terraform apply
```

### 5. リソースの削除

```bash
terraform destroy
```

## ファイル構成

- `main.tf` - メイン設定ファイル（プロバイダーとトピックリソース定義）
- `variables.tf` - 変数定義
- `outputs.tf` - 出力定義

## サンプルトピック

デフォルトで以下のトピックが定義されています：

1. **terraform-managed-topic**
   - パーティション: 3
   - レプリケーションファクター: 3
   - 保持期間: 7日間

2. **orders**
   - パーティション: 6
   - レプリケーションファクター: 3
   - 保持期間: 30日間

## カスタムトピックの追加

`main.tf` に新しいリソースブロックを追加してください：

```hcl
resource "kafka_topic" "my_custom_topic" {
  name               = "my-custom-topic"
  replication_factor = 3
  partitions         = 3

  config = {
    "cleanup.policy" = "delete"
    "retention.ms"   = "604800000"  # 7 days
  }
}
```

## トピック設定パラメータ

よく使用される設定パラメータ：

- `cleanup.policy` - `delete` または `compact`
- `retention.ms` - メッセージ保持期間（ミリ秒）
- `segment.ms` - セグメントローリング期間（ミリ秒）
- `min.insync.replicas` - 最小同期レプリカ数
- `max.message.bytes` - 最大メッセージサイズ

## 注意事項

- トピックの削除は慎重に行ってください（データが失われます）
- レプリケーションファクターはブローカー数を超えることはできません
- 本番環境では `terraform plan` で必ず変更内容を確認してから適用してください
