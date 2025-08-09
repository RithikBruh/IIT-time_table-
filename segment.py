from datetime import datetime


def get_current_segment(time_data=None):

    if time_data:
        #time_data = "dd-mm-yyyy"
        date = time_data[3:5] + "-" + time_data[0:2]
    else:
        now = datetime.now()
        date = now.strftime("%m-%d")

    # Define segment dates
    semgent_data = {
        "1-2" : ["07-28","09-01"],
        "3-4" : ["09-02","10-13"],
        "5-6" : ["10-14","11-18"],
    }

    # Determine current segment based on date
    for key, value in semgent_data.items():
        
        if value[0] <= date <= value[1]:
            segment_now_in = key
            break
        
    try :
        return int(segment_now_in[0])
    except NameError:
        return None
    

if __name__ == "__main__":
    print(get_current_segment())
