from datetime import datetime
from time import sleep


def main():
    print("Press Ctrl+C to stop the clock.")    
   
    try:
        while True:
            timeNow = datetime.now()
            if(timeNow.hour >= 12):
                am_pm = "PM"
            else:
                am_pm = "AM"
            # print(am_pm)
            if(timeNow.hour > 9 and timeNow.hour < 18):
                working_hours = "Working hours"
            else:
                working_hours = "Non-working hours"

            print(timeNow.strftime("%H:%M:%S"),am_pm ,working_hours,  end="\r", flush=True)
            sleep(1)
    except KeyboardInterrupt:
        print("Clock stopped.")


if __name__ == "__main__":
    main()