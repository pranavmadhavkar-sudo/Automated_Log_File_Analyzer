from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from collections import Counter
import time

LOG_FILE = "system.log"
log_count = Counter()
last_position = 0

class LogHandler(FileSystemEventHandler):
    def on_modified(self, event):
        global last_position
        if event.src_path.endswith(LOG_FILE):
            with open(LOG_FILE, "r") as file:
                file.seek(last_position)
                for line in file:
                    if "ERROR" in line:
                        log_count["ERROR"] += 1
                        print("🚨 ERROR:", line.strip())
                    elif "WARNING" in line:
                        log_count["WARNING"] += 1
                        print("⚠️ WARNING:", line.strip())
                    elif "INFO" in line:
                        log_count["INFO"] += 1
                        print("ℹ️ INFO:", line.strip())

                last_position = file.tell()

            print("\n--- Live Summary ---")
            print("Errors   :", log_count["ERROR"])
            print("Warnings :", log_count["WARNING"])
            print("Info     :", log_count["INFO"])
            print("-------------------\n")

if __name__ == "__main__":
    observer = Observer()
    handler = LogHandler()
    observer.schedule(handler, ".", recursive=False)
    observer.start()

    print("📡 Real-time log monitoring started...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
