import pulsar

client = pulsar.Client('pulsar://localhost:6650')
producer = client.create_producer('persistent://my-tenant/my-namespace/test-topic')

for i in range(10):
    msg = f"Message {i}"
    producer.send(msg.encode('utf-8'))
    print(f"Sent: {msg}")

client.close()