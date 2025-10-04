output "example_topic_name" {
  description = "Name of the example topic"
  value       = kafka_topic.example_topic.name
}

output "example_topic_partitions" {
  description = "Number of partitions for example topic"
  value       = kafka_topic.example_topic.partitions
}

output "orders_topic_name" {
  description = "Name of the orders topic"
  value       = kafka_topic.orders_topic.name
}
