from pyscript import document

def calculate_grade(event):
    # Get values from inputs
    fname = document.getElementById("fname").value
    lname = document.getElementById("lname").value

    sci = float(document.getElementById("sciGrade").value)
    math = float(document.getElementById("mathGrade").value)
    eng = float(document.getElementById("engGrade").value)
    ict = float(document.getElementById("ictGrade").value)
    fil = float(document.getElementById("filGrade").value)
    mapeh = float(document.getElementById("mapehGrade").value)
    cat = float(document.getElementById("catGrade").value)
    tle = float(document.getElementById("tleGrade").value)

    subjects = ["Science", "Math", "English", "ICT", "Filipino", "MAPEH", "CAT", "TLE"]
    units = (5, 5, 4, 5, 4, 3, 2, 4)
    grades = [sci, math, eng, ict, fil, mapeh, cat, tle]

    total_units = sum(units)
    weighted_sum = sum(grades[i] * units[i] for i in range(len(grades)))
    gwa = weighted_sum / total_units

    output = document.getElementById("output")
    output.innerHTML = f"""
        <h3>Student Info</h3>
        Name: {fname} {lname}<br>
        Subjects: {subjects}<br>
        Grades: {grades}<br>
        <b>General Weighted Average:</b> {gwa:.2f}<br>
    """

    if gwa >= 90:
        msg = "Excellent work!"
    elif gwa >= 85:
        msg = "Very Good!"
    elif gwa >= 80:
        msg = "Satisfactory."
    elif gwa >= 75:
        msg = "Needs improvement."
    else:
        msg = "Failing grade."

    output.innerHTML += f"<p>{msg}</p>"


from pyscript import display, document

def emoClub(e):
    club = {
        'name': 'Emo Club',
        'Description': 'A club where people get to express their sad thoughts to one another, so nobody feels alone in this world.',
        'Meeting time': '4:20-5:20pm',
        'Location': 'Room 143',
    }

    text = f"""
    {club['name']}
    Description: {club['Description']}
    Meeting Time: {club['Meeting time']}
    Location:{club['Location']}
    """

    display(text, target="output", append=False)

def emoClub(e):
    club = {
        'name': 'Emo Club',
        'Description': 'A club where people get to express their sad thoughts to one another, so nobody feels alone in this world.',
        'Meeting time': '4:20-5:20pm',
        'Location': 'Room 143',
    }

    text = f"""
    {club['name']}
    Description: {club['Description']}
    Meeting Time: {club['Meeting time']}
    Location:{club['Location']}
    """

    display(text, target="output", append=False)


def weldingClub(e):
    club = {
        'name': 'Welding Club',
        'Description': 'Learn welding basics and metalworking skills.',
        'Meeting time': '3:00-4:00pm',
        'Location': 'Workshop Area',
    }

    text = f"""
    {club['name']}
    Description:{club['Description']} 
    Meeting Time: {club['Meeting time']} 
    Location: {club['Location']} 
    """

    display(text, target="output", append=False)


def archeryClub(e):
    club = {
        'name': 'Archery Club',
        'Description': 'Practice archery and learn proper shooting form.',
        'Meeting time': '4:00-5:00pm',
        'Location': 'Gym Field',
    }

    text = f"""
    {club['name']} 
    Description:{club['Description']} 
    Meeting Time:{club['Meeting time']} 
    Location:{club['Location']} 
    """

    display(text, target="output", append=False)

