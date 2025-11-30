from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'listen_events',
    bootstrap_servers='127.0.0.1:9092',
    group_id='my_group',
    auto_offset_reset='earliest',
    enable_auto_commit=False
)
 
for message in consumer:
    print(f"{message.key}: {message.value}")
    consumer.commit()
