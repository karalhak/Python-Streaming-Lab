"""
consumer.py
----------------
This file contains the logic for a Consumer that continuously reads messages
from the queue and processes them.

The Consumer runs forever, just like a streaming system.
"""

import time
from queue import Queue

class Consumer:
    def __init__(self, q):
        self.q=q
        self.total_amount=0.0
        self.event_count=0
        """
        PARAMETERS:
        - q : the shared queue (simulated topic)

        TODO:
        - Store the queue.
        - Initialize any state variables you may want later,
          e.g. a running total for stateful computations.
        """
        

    def start(self):
        while True:
            event = self.q.get()
            print(f"[Consumer] Received:{event}")
        """
        Main loop of the consumer.

        TODO:
        - Continuously call q.get() to receive events.
        - Print the event received.
        - Pass it to the process() function.
        """
    

    def process(self, event):
        time.sleep(0.2)
        amount = float(event.get("amount", 0))
        if amount <= 0:
            print(f"[Consumer] Ignored transaction with non-positive amount: {amount}")
            return

        self.total_amount += amount
        self.event_count += 1

        print(
            f"[Consumer] Processed #{self.event_count} | "
            f"Amount: ${amount:.2f} | Running Total: ${self.total_amount:.2f}"
        )
        
        """
        TODO:
        - Simulate some processing time using time.sleep().
        - Transform fields (e.g., convert amount to float).
        - Implement optional filtering conditions.
        - Update any state (example: running total).
        """
   

# Debugging test

if __name__ == "__main__":
    """
    Run this alone to see consumer behavior.

    Note: It will block waiting for messages since no producer is running.
    """
    q = Queue()
    consumer = Consumer(q)
    consumer.start()
