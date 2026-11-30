"""
producer.py
----------------
This file contains the logic for a Producer that simulates a real-time data
stream by reading events from a CSV file and sending them one by one into a queue.

"""

import csv
import time
import random
from queue import Queue

class CSVProducer:
    def __init__(self, csv_path, q, delay=1.0):
        self.csv_path = csv_path
        self.q = q
        self.delay = delay
        """
        PARAMETERS:
        - csv_path : path to the CSV file (str)
        - q        : queue acting as our 'topic'
        - delay    : time to wait between sending each row (float)

       TODO : Implement the __init__ method to initialize the producer.
       """
    def start(self):
        with open(self.csv_path, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                print(f"[Producer] Sending: {row}")
                self.q.put(row)

                # Simulate irregular network arrival delays around self.delay
                jitter = random.uniform(-0.2, 0.2) * self.delay
                time.sleep(max(0.05, self.delay + jitter))

        print("[Producer] Finished streaming all rows from CSV.")
        """
        This method should:
        1. Open the CSV file.
        2. Loop through each row 
        3. Print the row being sent.
        4. Push it into the queue 
        5. Sleep for 'delay' seconds to simulate streaming.

        TODO:
        - Implement the streaming behavior.
        - Optional: Add random jitter to simulate irregular network delays.
        """
      


# Debugging test

if __name__ == "__main__":
    """
    Run this file alone to test your producer.

    Expected behavior:
    - It should print rows from the CSV file every 'delay' seconds.
    """
   
