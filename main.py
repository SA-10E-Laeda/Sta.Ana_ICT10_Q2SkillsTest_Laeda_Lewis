from pyscript import display, document

# Define club information using dictionaries
club_info = {
            "taekwondo": {
                "name": "Taekwondo Club",
                "description": "A club for Taekwondo athletes to learn, improve their skils and belt",
                "meeting_time": "Every Wednesday and Thursday 3:30-5:00 PM",
                "location": "Foro Romano Hall",
                "advisor": "Mr. Santos",
                "members": 30,
                "category": "Physical"
            },
            "drama": {
                "name": "Drama Club",
                "description": "A place where students can learn and act in the art of theatre",
                "meeting_time": "Every Monday and Thursday 4:00-6:00 PM",
                "location": "MM Hall",
                "advisor": "Ms. Evangelista",
                "members": 24,
                "category": "Arts"
            },
            "robotics": {
                "name": "Robotics Club",
                "description": "Create and program bots for competitions and everyday use",
                "meeting_time": "Every Tuesday 3:45-5:30 PM",
                "location": "Computer Lab",
                "advisor": "Ms. Pasco",
                "members": 20,
                "category": "Academic"
            },
            "math": {
                "name": "Math Club",
                "description": "Help students develop their arithmatic and solving skills",
                "meeting_time": "Every Friday 3:30-5:00 PM",
                "location": "Room 507",
                "advisor": "Ms. Carabot",
                "members": 25,
                "category": "Academic"
            },
            "basketball": {
                "name": "Basketball Club",
                "description": "For basketball players aiming to compete and play better",
                "meeting_time": "Every Tuesday and Wednesday 3:45-5:15 PM",
                "location": "Quadrangle",
                "advisor": "Mr. Bardos",
                "members": 30,
                "category": "Physical"
            },
            "coding": {
                "name": "Coding Club",
                "description": "Guide students to create codes for websites and other programs",
                "meeting_time": "Every Thursday 2:45-4:00 PM",
                "location": "Comp Lab",
                "advisor": "Mr. Lentos",
                "members": 25,
                "category": "Academic"
            },
            "volleyball": {
                "name": "Volleyball Club",
                "description": "A place volleyball players can improve their skills and compete",
                "meeting_time": "Every Wednesday 4:30-6:00 PM",
                "location": "Quadrangle",
                "advisor": "Ms. Carana",
                "members": 28,
                "category": "Physical"
            },
            "calisthenics": {
                "name": "Calisthenics Club",
                "description": "To help student athletes get stronger and bigger through bodyweight workouts",
                "meeting_time": "Every Tuesday and Thursday 3:45-5:15 PM",
                "location": "Room 410",
                "advisor": "Mr. Calant",
                "members": 24,
                "category": "Physical"
            },
            "paleontology": {
                "name": "Paleontology Club",
                "description": "A club that encourages students enthusiasm about extinct anume",
                "meeting_time": "Every Tuesday 3:45-5:15 PM",
                "location": "Room 367",
                "advisor": "Ms. Belent",
                "members": 25,
                "category": "Academic"
            },
            "science": {
                "name": "Science Club",
                "description": "To help students enthusiastic in science to learn and apply lessons",
                "meeting_time": "Every Friday 3:45-5:15 PM",
                "location": "Science Lab",
                "advisor": "Mr. Talatin",
                "members": 30,
                "category": "Academic"
            },
            "": {
                "name": "",
                "description": "",
                "meeting_time": "",
                "location": "",
                "advisor": "",
                "members": "",
                "category": ""
            }
        }
        
def show_club_info(e):
    selected_club = document.getElementById("club-select").value
    info_div = document.getElementById("club-info")

    info = club_info.get(selected_club, club_info[""])

    info_div.innerHTML = f"""
        <span class="club-title">{info['name']}</span>
        <p><strong>Description:</strong> {info['description']}</p>
        <p><strong>Meeting Time:</strong> {info['meeting_time']}</p>
        <p><strong>Location:</strong> {info['location']}</p>
        <p><strong>Advisor:</strong> {info['advisor']}</p>
        <p><strong>Number of Members:</strong> {info['members']}</p>
        <p><strong>Category:</strong> {info['category']}</p>
    """