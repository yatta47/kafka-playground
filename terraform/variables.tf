variable "kafka_brokers" {
  description = "List of Kafka broker addresses"
  type        = list(string)
  default     = [
    "kafka-1:9092",
    "kafka-2:9094",
    "kafka-3:9095"
  ]
}

variable "default_replication_factor" {
  description = "Default replication factor for topics"
  type        = number
  default     = 3
}

variable "default_partitions" {
  description = "Default number of partitions for topics"
  type        = number
  default     = 3
}
