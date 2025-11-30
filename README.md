# qdebc-pr2-spotify

This project aims to build a robust data infrastructure capable of handling, processing, storing, and generating reports from large volumes of real-time data for a company similar to Spotify. The infrastructure supports high-throughput data ingestion, real-time processing, efficient storage, and seamless reporting capabilities.

## Data Modeling

Structured event data is represented as Python dataclasses in `src/models.py`, and aligns with the real-time pipeline's Spark schemas.

- `StatusChangeEvent`
- `PageViewEvent`
- `AuthEvent`
- `ListenEvent`

These classes offer field-level type safety and easy instantiation for serialization, validation, and enrichment. Example usage:

```python
from src.models import ListenEvent

# Creating an event instance from consumed JSON:
event = ListenEvent(**json_dict)
```

## Project Structure

```
qdebc-pr2-spotify/
├── src/                   # Source code (pipeline modules, consumers, models)
├── scripts/               # Spark streaming jobs, command-line utilities
├── tests/                 # Unit and integration tests
├── config/                # Configuration files
├── requirements.txt       # Python dependencies
├── docker-compose.yml     # Service orchestration
├── README.md
```

## Setup

> **Requires:** Python 3.8+, Docker, Docker Compose

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Deploy infrastructure (from repo root):
   ```bash
   docker-compose -f docker-compose.yml up -d
   ```

## Running the Pipeline

- **Spark streaming:**
  Run the main Spark Streaming job:
  ```bash
  python scripts/spark_streaming.py
  ```
- **Kafka consumer:**
  Run standalone message consumer:
  ```bash
  python src/consumer.py
  ```

## Architecture Overview

- **Kafka**: Multi-topic event ingestion
- **Spark Structured Streaming**: Real-time ETL and aggregations
- **Hadoop HDFS**: Partitioned data storage in Parquet format
- **Docker**: Manages all services in containers

### UIs and Catalog
- Redpanda console: http://localhost:8081
- Kafka UI: http://localhost:8082
- Hadoop Namenode: http://localhost:9870/dfshealth.html#tab-overview
- Resource Manager: http://localhost:8088/

## Testing

Unit tests are in the `tests/` directory. Run:
```bash
pytest tests/
```

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request with your changes. See `CONTRIBUTING.md` if available.

## Contact
For any questions or suggestions, please reach out to our team.
