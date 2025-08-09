from segment import get_current_segment
import json
from datetime import datetime
import requests
from bs4 import BeautifulSoup

# Load slots and common courses from JSON files
with open("slots.json", "r") as file:
    slots = json.load(file)
with open("common_courses.json", "r") as file:
    common_courses = json.load(file)

courses_i_took = {}

# Input data

now = datetime.now()
day = now.strftime("%A")  # Get the current day of the week
segment_now_in = get_current_segment()  # 1 means segment 1-2, 3 means segment 3-4

# TODO : having exceptions like course cancelled or postponed


def isValid_course(
    cell_values,
):
    """
    Check if the segment is valid based on the segment we are in
    """
    segment_in = int(cell_values[-2][0])
    segment_out = int(cell_values[-2][2])

    return segment_now_in >= segment_in and segment_now_in < segment_out


def get_time_from_slot(slot):
    """ Convert slot to time format
    """
    slot = str(slot)

    if len(slot) <= 3 and len(slot) > 0:
        # its conventional slot
        # print(slot)
        return slots[slot]
    elif len(slot) == 0:
        return "Not Assigned Yet"


def get_time_table(day=day, time_data=None):

    if time_data:
        # If time_data is provided, use it Override the current day (segment)
        global segment_now_in
        segment_now_in = get_current_segment(time_data)

    with open("courses.json", "r") as file:
        data = json.load(file)
        course_codes = data["course_codes"]  # Get the course codes from the JSON file

    url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTiAdsIP4l6e7XYGzO3aD5n_22sK1ZvTocimU_ikrHRrVklwsVfovNQ3-KXpext75cfCKeYJhTl2r4w/pubhtml"

    # Add headers to pretend you're a browser
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    table = soup.find("table", class_="waffle")

    try:
        rows = table.find_all("tr")

    except:
        print("Cannot access google sheet, using local file")
        with open("sheet.html", "r", encoding="utf-8") as file:
            soup = BeautifulSoup(file, "html.parser")
            table = soup.find("table", class_="waffle")
            rows = table.find_all("tr")

    my_courses_this_segment = []

    global courses_i_took
    courses_i_took = {}

    # Getting all my_courses from the table
    for row in rows:
        cells = row.find_all("td")
        # Extract text from each cell and strip whitespace
        cell_values = [cell.get_text(strip=True) for cell in cells]

        # Check if the row has enough cells to avoid index errors
        if cell_values and len(cell_values) >= 4:
            del cell_values[-1]  # last cell is empty so not needed
            course_code = cell_values[3]

            if course_code in course_codes:
                courses_i_took[course_code] = cell_values[4]
                if isValid_course(cell_values):
                    if course_code in common_courses.keys():
                        # checking if the course is common or not if yes then replace the course data
                        cell_values = common_courses[course_code]
                    else:
                        # cell_values = [cell_values[i] for i in range(len(cell_values)) if i not in indexs_to_remove]
                        p = cell_values[4]
                        q = cell_values[-1]
                        r = cell_values[8][0]
                        cell_values = [p, q, r]

                    my_courses_this_segment.append(cell_values)

    my_courses_this_segment = sorted(
        my_courses_this_segment, key=lambda x: get_time_from_slot(x[2])
    )  # sort by time

    courses = ""

    for course in my_courses_this_segment:
        time_data = get_time_from_slot(course[2])
        # time_data = [[day,time],[day,time]...]
        for days in time_data:
            if days[0] == day:
                courses += (
                    f"\nCourse : {course[0]} \nPlace : {course[1]} \nTime : {days[1]}\n"
                )

    # Code to cover the special cases

    if day == "Wednesday":
        courses += f"\nCourse : Matrix Theory \nPlace : LHC-4 \nTime : 14:30-17:30\n"

    elif day == "Thursday":
        courses += (
            f"\nCourse : C Programming Lab  \nPlace : IDK \nTime : 18:00-before 20:30\n"
        )

    ################################

    if courses:
        return courses
    else:
        return "No classes found for today."


if __name__ == "__main__":
    time_table = get_time_table()
