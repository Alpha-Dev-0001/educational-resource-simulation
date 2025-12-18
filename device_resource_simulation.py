# Educational Simulation Tool to learn about Resource Abuse on Devices
# Author: Alpha-Dev-0001
# Disclaimer: This tool is for educational purposes only.
# Do NOT misuse this script under any circumstances.

import threading
import time

def simulate_cpu_stress():
    """Simulates high CPU usage by running an infinite loop"""
    while True:
        pass  # Busy-wait to consume CPU cycles

def simulate_memory_stress():
    """Simulates high memory usage by allocating large objects indefinitely"""
    memory_hog = []
    while True:
        memory_hog.append("X" * 10**6)  # Allocate ~1 MB per iteration
        time.sleep(0.1)  # Small sleep to prevent excessive memory spikes

def simulate_thread_spam():
    """Simulates excessive threading to overload the system"""
    def dummy_thread():
        while True:
            time.sleep(1)  # Dummy thread doing no useful work

    for _ in range(1000):  # Spawn a large number of threads
        threading.Thread(target=dummy_thread).start()

def main():
    print("Educational Simulation Tool for Resource Overutilization")
    print("-" * 60)
    print("WARNING: This tool will simulate resource overutilization.")
    print("Use this only in a controlled environment (e.g., a VM).")
    print("-" * 60)

    print("Choose the type of resource to stress:")
    print("1. CPU Stress")
    print("2. Memory Stress")
    print("3. Thread Overload")
    print("4. Cancel")

    choice = input("Enter your choice (1/2/3/4): ")

    if choice == "1":
        print("Simulating CPU stress... (Press CTRL+C to stop)")
        simulate_cpu_stress()
    elif choice == "2":
        print("Simulating Memory stress... (Press CTRL+C to stop)")
        simulate_memory_stress()
    elif choice == "3":
        print("Simulating Thread spam... (Press CTRL+C to stop)")
        simulate_thread_spam()
    elif choice == "4":
        print("Operation canceled. Exiting.")
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSimulation stopped. Exiting...")