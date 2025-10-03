import pika

credentials = pika.PlainCredentials("guest", "guest")
connection_params = pika.ConnectionParameters(host='localhost', port=5672, credentials=credentials)
connection = pika.BlockingConnection(connection_params)
channel = connection.channel()

exchange_name = 'broadcast_exchange'

channel.exchange_declare(exchange=exchange_name, exchange_type='fanout')
print(f"Exchange-ul '{exchange_name}' de tip 'fanout' a fost creat.")

try:
   while True:
        message = input("Message: ")
        if message.strip():
            channel.basic_publish(exchange=exchange_name, routing_key='', body=message)
            print(f"Mesaj trimis: {message}")
finally:
    print("Inchidere conexiune")
    connection.close()