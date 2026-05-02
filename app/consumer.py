import pulsar

client = pulsar.Client('pulsar://localhost:6650')
consumer = client.subscribe(
    'persistent://my-tenant/my-namespace/test-topic',
    subscription_name='my-sub',
    consumer_type=pulsar.ConsumerType.Shared
)

print("Listening...")
try:
    while True:
        msg = consumer.receive()
        print(f"Received: {msg.data().decode('utf-8')}")
        consumer.acknowledge(msg)
except KeyboardInterrupt:
    pass
finally:
    client.close()