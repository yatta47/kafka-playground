terraform {
  required_providers {
    kafka = {
      source  = "Mongey/kafka"
      version = "~> 0.7.0"
    }
  }
}

provider "kafka" {
  bootstrap_servers = [
    "kafka-1:9092",
    "kafka-2:9094",
    "kafka-3:9095"
  ]
}

# Example: Create a topic
resource "kafka_topic" "example_topic" {
  name               = "terraform-managed-topic"
  replication_factor = 3
  partitions         = 3

  config = {
    "cleanup.policy" = "delete"
    "retention.ms"   = "604800000" # 7 days
    "segment.ms"     = "86400000"  # 1 day
  }
}

# Example: Create another topic with different settings
resource "kafka_topic" "orders_topic" {
  name               = "orders"
  replication_factor = 3
  partitions         = 6

  config = {
    "cleanup.policy"    = "delete"
    "retention.ms"      = "2592000000" # 30 days
    "min.insync.replicas" = "2"
  }
}
