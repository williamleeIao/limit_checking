import os
import random
import time
from pathlib import Path

folder_path = os.path.dirname(os.path.abspath(__file__))
print (folder_path)

def generate_text_file():
    """Generate text file with date time and data
    """
    time_date = time.localtime()
    formatted_time = time.strftime("%Y-%m-%d_%H_%M_%S", time_date)
    file_name = f"{formatted_time} .txt"
    abs_file_name = Path(folder_path) / "Data_folders" /file_name
    for i in range(0,96):
        data = random.randint(21,50)
        logged_time_date = time.localtime()
        formatted_time = time.strftime("%Y-%m-%d_%H:%M:%S", logged_time_date)
        time.sleep(5)  # Generate data for every 5 sec
        with open (abs_file_name, "a", encoding= "utf-8") as write_file:
            write_file.write(f"{formatted_time}\t{data}\n")



def main():
    print("Hello from generate-text-file!")
    generate_text_file()


if __name__ == "__main__":
    main()
