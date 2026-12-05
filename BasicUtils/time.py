from datetime import datetime
from time import sleep


def main():
    try:
        while True:
            print(datetime.now().strftime("%H:%M:%S"), end="\r", flush=True)
            sleep(1)
    except KeyboardInterrupt:
        print()


if __name__ == "__main__":
    main()