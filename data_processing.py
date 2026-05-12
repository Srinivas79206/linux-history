import time

def main():
    a = 0
    try:
        while True:
            # Incrementing by 5 based on your previous logs
            a += 5 
            print(f"updated value of a:{a}", flush=True)
            
            # Wait for 3 seconds
            time.sleep(3)
    except KeyboardInterrupt:
        print("\nProcess stopped by user.")

if __name__ == "__main__":
    main()
