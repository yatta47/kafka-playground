# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Kafka playground repository for experimenting and learning Apache Kafka concepts. The repository name "kafka-playground" and README note "kafkaの確認" (Kafka verification/testing) indicate this is for hands-on Kafka exploration.

**Architecture:** KRaft mode (Kafka Raft) - Zookeeper-free cluster with 3 brokers in Combined mode (each node acts as both broker and controller).

## Directory Structure

```
kafka-playground/
├── docker/                    # All Docker-related files
│   ├── producer/             # Python producer + k6 load testing
│   │   ├── Dockerfile        # Includes Python, k6 with Kafka extension
│   │   ├── producer.py       # Python producer script
│   │   ├── requirements.txt
│   │   └── k6/              # k6 load test scripts
│   │       ├── producer.js
│   │       └── README.md
│   ├── consumer/             # Python-based consumer
│   │   ├── Dockerfile
│   │   ├── consumer.py
│   │   └── requirements.txt
│   ├── kafka-tools/          # Kafka CLI tools + Terraform
│   │   └── Dockerfile
│   └── docker-compose.yml    # Main orchestration file
├── terraform/                # Terraform configurations for topic management
│   ├── main.tf              # Main Terraform configuration
│   ├── variables.tf         # Variable definitions
│   ├── outputs.tf           # Output definitions
│   └── README.md            # Terraform usage guide
├── CLAUDE.md                 # This file
├── README.md                 # Quick start guide
└── .gitignore
```

## Project Status

This repository includes:

- **Kafka Cluster**: 3-broker KRaft mode cluster with high availability
- **Kafka UI**: Web-based management interface at http://localhost:8080
- **Producer Container**: Interactive container with Python producer script and k6 load testing tool
- **Consumer Container**: Interactive container with Python consumer script
- **Kafka Tools**: Container with standard Kafka CLI tools and Terraform for infrastructure as code topic management

## Expected Development Workflow

When adding Kafka examples:

1. Create separate directories for different Kafka concepts (e.g., `producers/`, `consumers/`, `streams/`)
2. Include Docker Compose configuration for local Kafka cluster setup
3. Provide language-specific clients (Java, Python, Node.js, Go, etc.) as needed
4. Document connection properties and configuration for each example

## Key Kafka Concepts to Support

- **Topics and Partitions**: Message organization structure
- **Consumer Groups**: Parallel message processing patterns
- **Offset Management**: Tracking message consumption progress
- **Serialization**: Message format handling (Avro, JSON, Protobuf)
- **Kafka Streams**: Stream processing applications (if implemented)

## Development Commands

### Kafka Cluster Management

Start the Kafka cluster (3 brokers + Kafka UI + Producer + Consumer):
```bash
docker-compose -f docker/docker-compose.yml up -d
```

Stop the cluster:
```bash
docker-compose -f docker/docker-compose.yml down
```

Stop and remove all data:
```bash
docker-compose -f docker/docker-compose.yml down -v
```

View logs:
```bash
docker-compose -f docker/docker-compose.yml logs -f kafka-1  # or kafka-2, kafka-3
```

### Kafka UI Access

Access Kafka UI at: http://localhost:8080

The UI provides:
- Topic creation and management
- Message browsing and publishing
- Consumer group monitoring
- Broker and cluster health visualization

### Producer and Consumer Containers

Start the containers (they will run in the background, waiting for commands):
```bash
docker-compose -f docker/docker-compose.yml up -d producer consumer
```

**Using Producer Container:**
```bash
# Attach to producer container
docker exec -it kafka-producer bash

# Inside container - Run Python producer
python producer.py

# Inside container - Run k6 load test
k6 run k6/producer.js

# Inside container - Custom k6 test
k6 run --vus 20 --duration 2m k6/producer.js

# One-line execution from host
docker exec -it kafka-producer python producer.py
docker exec -it kafka-producer k6 run k6/producer.js
```

**Using Consumer Container:**
```bash
# Attach to consumer container
docker exec -it kafka-consumer bash

# Inside container - Run Python consumer
python consumer.py

# One-line execution from host
docker exec -it kafka-consumer python consumer.py
```

**Environment Variables (set in docker-compose.yml):**

Producer:
- `KAFKA_BROKERS`: kafka-1:9092,kafka-2:9094,kafka-3:9095
- `TOPIC_NAME`: test-topic
- `INTERVAL`: 5 (seconds)

Consumer:
- `KAFKA_BROKERS`: kafka-1:9092,kafka-2:9094,kafka-3:9095
- `TOPIC_NAME`: test-topic
- `GROUP_ID`: test-consumer-group
- `AUTO_OFFSET_RESET`: earliest

### Kafka Standard Tools

Start the kafka-tools container:
```bash
docker-compose -f docker/docker-compose.yml --profile tools up -d kafka-tools
```

Execute Kafka CLI commands:
```bash
# Enter the tools container
docker exec -it kafka-tools bash

# Or execute commands directly
docker exec -it kafka-tools kafka-topics --list --bootstrap-server kafka-1:9092
```

Common Kafka CLI commands:
```bash
# Create topic with replication
docker exec -it kafka-tools kafka-topics --create --topic test-topic --partitions 3 --replication-factor 3 --bootstrap-server kafka-1:9092

# List topics
docker exec -it kafka-tools kafka-topics --list --bootstrap-server kafka-1:9092

# Describe topic
docker exec -it kafka-tools kafka-topics --describe --topic test-topic --bootstrap-server kafka-1:9092

# Console producer
docker exec -it kafka-tools kafka-console-producer --topic test-topic --bootstrap-server kafka-1:9092

# Console consumer
docker exec -it kafka-tools kafka-console-consumer --topic test-topic --from-beginning --bootstrap-server kafka-1:9092

# Console consumer with key
docker exec -it kafka-tools kafka-console-consumer --topic test-topic --from-beginning \
  --property print.key=true --property key.separator=":" --bootstrap-server kafka-1:9092

# List consumer groups
docker exec -it kafka-tools kafka-consumer-groups --list --bootstrap-server kafka-1:9092

# Describe consumer group
docker exec -it kafka-tools kafka-consumer-groups --describe --group test-consumer-group --bootstrap-server kafka-1:9092
```

### Terraform Topic Management

The kafka-tools container includes Terraform for Infrastructure as Code topic management. Terraform files are mounted from `terraform/` directory and can be edited on your host machine.

**Using Terraform:**
```bash
# Enter kafka-tools container
docker exec -it kafka-tools bash

# Initialize Terraform (first time only)
terraform init

# Preview changes
terraform plan

# Apply changes (create/update topics)
terraform apply

# Destroy all managed topics
terraform destroy
```

**Editing Terraform configurations:**
Edit files in `terraform/` directory on your host machine:
- `terraform/main.tf` - Topic definitions
- `terraform/variables.tf` - Variables
- `terraform/outputs.tf` - Outputs

**Example topic definition:**
```hcl
resource "kafka_topic" "my_topic" {
  name               = "my-custom-topic"
  replication_factor = 3
  partitions         = 6

  config = {
    "cleanup.policy" = "delete"
    "retention.ms"   = "604800000"  # 7 days
  }
}
```

See `terraform/README.md` for detailed usage instructions.

### Connection Details

**From host machine:**
- Kafka brokers: `localhost:19092`, `localhost:19094`, `localhost:19095`
- Kafka UI: `http://localhost:8080`

**From within Docker network:**
- Kafka brokers: `kafka-1:9092`, `kafka-2:9094`, `kafka-3:9095`
- Controller quorum: `kafka-1:9093`, `kafka-2:9093`, `kafka-3:9093` (internal)

**KRaft Mode Details:**
- No Zookeeper dependency - metadata managed by Kafka itself
- Combined mode: Each broker serves as both broker and controller
- Cluster ID: `MkU3OEVBNTcwNTJENDM2Qk`
- Controller quorum requires majority (2/3) for consensus
