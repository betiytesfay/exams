# db.py

FILES = {
    "Semester 1": {
        "Global Trend": [
            {"file_name": "Global Trend Exam 1",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/GlobalTrend/Global%20Trends%20Final%20Exam%202%20AAU.pdf"},
            {"file_name": "Global Trend Exam 2",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/GlobalTrend/Global%20trends%20final1.pdf"},

        ],
        "English": [
            {"file_name": "English Exam 1",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/English/english%20final1.pdf"},
            {"file_name": "English Exam 2",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/English/English%20final2.pdf"},

        ],
        "Economics": [
            {"file_name": "Economics Exam 1",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Economics/AAU_FINAL_EXAM_Economics.pdf"},
            {"file_name": "Economics Exam 2",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Economics/economics%20final1.pdf"},

        ],
        "Social anthropology": [
            {"file_name": "Social Anthropology Exam 1",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Anthropology/Anthropology%20Final4.pdf"},
            {"file_name": "Social Anthropology Exam 2",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Anthropology/Anthropology%20_FINAL%20_%20AAU_2014E.C.pdf"},
            {"file_name": "Social Anthropology Exam 3",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Anthropology/Anthropology%20final1.pdf"},
            {"file_name": "Social Anthropology Exam 4",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Anthropology/Anthropology%20final2.pdf"},
            {"file_name": "Social Anthropology Exam 5",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Anthropology/Anthropology%20final3.pdf"},
        ],
        "Enterpreneurship": [
            {"file_name": "Entrepreneurship Exam 1",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Enterprenurship/Entrepreneurship%20final1.pdf"},
            {"file_name": "Entrepreneurship Exam 2",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Enterprenurship/Entrepreneurship%20final2.pptx"},
            {"file_name": "Entrepreneurship Exam 3",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Enterprenurship/entrepreneurship%20final2.pdf"},
            {"file_name": "Entrepreneurship Exam 4",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/Enterprenurship/~%24Entrepreneurship%20final2.pptx"},

        ],
        "Emerging Technology": [
            {"file_name": "Emerging Technology Exam 1",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/EmergingTechnology/AAU_Emerging%20_Tech_Final_EXAM.pdf"},
            {"file_name": "Emerging Technology Exam 2",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/EmergingTechnology/Emerging%20Tech%20Final%20Exam%201%20(AAU).pdf"},
            {"file_name": "Emerging Technology Exam 3",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/EmergingTechnology/Emerging%20_Tech_Final_EXAM2(AAU).pdf"},
            {"file_name": "Emerging Technology Exam 4",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/EmergingTechnology/Emerging%20final1.pdf"},

        ],
        "Moral and Civics": [
            {"file_name": "Moral and Civics Exam 1",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/AAU%20Civics%20exam.docx"},
            {"file_name": "Moral and Civics Exam 2",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/AAU%20moral%20Civics%20Final%20Exam1.docx"},
            {"file_name": "Moral and Civics Exam 3",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/Civic%20final4.pdf"},
            {"file_name": "Moral and Civics Exam 4",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/Civics%20final1.pdf"},
            {"file_name": "Moral and Civics Exam 5",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/civics%20final3.pdf"},
            {"file_name": "Moral and Civics Exam 5",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/civics%20final2.pdf"},
            {"file_name": "Moral and Civics Exam 5",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/~%24U%20Civics%20exam.docx"},
            {"file_name": "Moral and Civics Exam 5",
                "file_url": "https://raw.githubusercontent.com/betiytesfay/exams/main/data/semester_1/moral%20and%20civis/~%24U%20moral%20Civics%20Final%20Exam1.docx"},
        ],
    },

    "Semester 2": {
        "Global Trend": [],
        "English": [],
        "Economics": [],
        "Social anthropology": [],
        "Enterpreneurship": [],
        "Emerging Technology": [],
        "Moral and Civics": [],
    }
}


def get_files(semester, course):
    return FILES.get(semester, {}).get(course, [])


def add_file(semester, course, file_name, file_url):
    """Add a file entry to the in-memory FILES store.

    This appends a dict with keys `file_name` and `file_url` to the
    appropriate semester/course list. Persistence is not implemented;
    data will be lost when the process stops. If you want persistence,
    I can add JSON or simple file-based storage.
    """
    if semester not in FILES:
        FILES[semester] = {}
    if course not in FILES[semester]:
        FILES[semester][course] = []
    FILES[semester][course].append({
        "file_name": file_name,
        "file_url": file_url,
    })
    return True
