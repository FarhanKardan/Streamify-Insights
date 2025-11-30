import pytest
from unittest.mock import patch, MagicMock

@patch('kafka.KafkaConsumer')
def test_consumer_reads_messages(MockKafkaConsumer):
    # Arrange
    mock_message = MagicMock()
    mock_message.key = b'key1'
    mock_message.value = b'value1'
    instance = MockKafkaConsumer.return_value
    instance.__iter__.return_value = [mock_message]

    import src.consumer  # This will import after patch

    # Should process messages
    instance.commit.assert_called()
