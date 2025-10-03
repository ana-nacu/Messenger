import pika

credentials = pika.PlainCredentials("guest", "guest")
connection_params = pika.ConnectionParameters(host='localhost', port=5672, credentials=credentials)
connection = pika.BlockingConnection(connection_params)
channel = connection.channel()

exchange_name = 'broadcast_exchange'
queue_name = 'receive_queue1'
queue_name1 = 'receive_queue2'

channel.queue_declare(queue=queue_name)
channel.queue_declare(queue=queue_name1)
channel.queue_bind(exchange=exchange_name, queue=queue_name)
channel.queue_bind(exchange=exchange_name, queue=queue_name1)
print(f"Queue {queue_name} created and bound to exchange {exchange_name}")
print(f"Queue {queue_name1} created and bound to exchange {exchange_name}")

try:
    def callback(ch, method, properties, body):
        print(f"Mesaj primit: {body.decode()}")


    channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
    channel.basic_consume(queue=queue_name1, on_message_callback=callback, auto_ack=True)

    print("Aștept mesaje...")
    channel.start_consuming()
finally:
    print("Inchidere conexiune")
    connection.close()