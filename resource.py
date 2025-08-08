
Video_links = {
    "AI Engineer": "https://www.youtube.com/watch?v=ZbZSe6N_BXs",
    "Enginner": "https://www.youtube.com/watch?v=5qap5aO4i9A",
    "Data Scientist": "https://www.youtube.com/watch?v=2OEL4P1Rz04",
    "Counselor":"https://www.youtube.com/watch?v=ZbZSe6N_BXs",
    "Teacher":"https://www.youtube.com/watch?v=5qap5aO4i9A",
    "Artist":"https://www.youtube.com/watch?v=2OEL4P1Rz04"
}


def get_Video_link(mood):
    return Video_links.get(mood)