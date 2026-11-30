"""
pipeline.py
----------------
This file launches BOTH producer and consumer using Python threads to simulate
a real streaming pipeline.

"""

import threading
from queue import Queue
from producer import CSVProducer
from consumer import Consumer

def main():
    """
    TODO:
    - Create the shared queue.
    - Instantiate the producer and consumer.
    - Create a thread for each.
    - Start both threads.
    - Optionally join them so the program runs continuously.

    The students should run:
        python pipeline.py
    and observe live streaming behavior.
    """
    event_queue = Queue()

    # 2. Instantiate the producer and consumer
    producer = CSVProducer("transactions.csv", event_queue, delay=0.5)
    consumer = Consumer(event_queue)

    # 3. Create a thread for each (daemon=True on consumer allows clean Ctrl+C exit)
    producer_thread = threading.Thread(target=producer.start)
    consumer_thread = threading.Thread(target=consumer.start, daemon=True)

    producer_thread.start()
    consumer_thread.start()

    producer_thread.join()
    consumer_thread.join()

if __name__ == "__main__":
    print("Starting the Python Streaming Pipeline...")
    main()
