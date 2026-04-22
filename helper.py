import re
import random
def get_response(user_input):
        
    user_input = user_input.strip().lower()

    # 🔹 Responses
    greeting_responses = [
        "Hello! How can I assist you today?",
        "Hi there! Need help with your academics?",
        "Hey! What would you like to know?"
    ]

    timetable_queries = [
        "Your classes start at 9 AM today.",
        "Today's timetable includes Math, Science, and English.",
        "You have 4 lectures scheduled today."
    ]

    next_class_responses = [
        "Your next class is at 11 AM.",
        "The upcoming lecture is Mathematics.",
        "You have a class in the next hour."
    ]

    exam_responses = [
        "Your exams start from 10th March.",
        "The next test is scheduled for Monday.",
        "You have exams coming up next week."
    ]

    subject_exam_responses = [
        "Math exam is on 12th March.",
        "Science exam is scheduled for 14th March.",
        "Please check the exam timetable for subject details."
    ]

    assignment_responses = [
        "Your next assignment is due on 25th February.",
        "You have one pending project.",
        "Make sure to submit your homework on time."
    ]

    deadline_responses = [
        "The deadline is this Friday.",
        "You need to submit it before 5 PM tomorrow.",
        "Last date for submission is 25th February."
    ]

    teacher_contact_responses = [
        "You can contact your teacher at teacher@school.com.",
        "Please reach out to your faculty via email.",
        "Teacher contact details are available on the portal."
    ]

    teacher_info_responses = [
        "Mr. Sharma teaches Mathematics.",
        "Science is taught by Ms. Gupta.",
        "Please check your timetable for faculty details."
    ]

    help_responses = [
        "I can help with timetable, exams, assignments, and more.",
        "Ask me about your academic schedule or deadlines.",
        "I'm here to assist you with student queries."
    ]

    capability_responses = [
        "I provide academic information like timetable and exams.",
        "I can help you track assignments and schedules.",
        "I answer common student queries."
    ]

    contact_responses = [
        "You can contact the admin office at 9876543210.",
        "Reach us via email at support@college.com.",
        "Visit the college office for more help."
    ]

    thanks_responses = [
        "You're welcome!",
        "Happy to help!",
        "Anytime!"
    ]

    bye_responses = [
        "Goodbye! Have a great day.",
        "See you later!",
        "Take care!"
    ]

    fallback_responses = [
        "Sorry, I didn't understand that.",
        "Can you please rephrase your question?",
        "I'm not sure about that. Try asking differently."
    ]

    # 🔹 Rule-Based Matching

    if re.search(r"\b(hi|hello|hey|good morning|good evening)\b", user_input, re.I):
        return random.choice(greeting_responses)

    elif re.search(r"\b(timetable|schedule|class timing|routine)\b", user_input, re.I):
        return random.choice(timetable_queries)

    elif re.search(r"\b(next lecture|next class|when.*class|upcoming class)\b", user_input, re.I):
        return random.choice(next_class_responses)

    elif re.search(r"\b(exam|test|assessment|paper)\b", user_input, re.I):
        return random.choice(exam_responses)

    elif re.search(r"\b(exam.*math|math.*exam|science.*exam|exam.*science)\b", user_input, re.I):
        return random.choice(subject_exam_responses)

    elif re.search(r"\b(assignment|project|homework|submission)\b", user_input, re.I):
        return random.choice(assignment_responses)

    elif re.search(r"\b(deadline|due date|last date|submit by)\b", user_input, re.I):
        return random.choice(deadline_responses)

    elif re.search(r"\b(teacher|faculty|professor|contact|email)\b", user_input, re.I):
        return random.choice(teacher_contact_responses)

    elif re.search(r"\b(who teaches|teacher for|faculty for)\b", user_input, re.I):
        return random.choice(teacher_info_responses)

    elif re.search(r"\b(help|support|assist|guide)\b", user_input, re.I):
        return random.choice(help_responses)

    elif re.search(r"\b(what can you do|features|services)\b", user_input, re.I):
        return random.choice(capability_responses)

    elif re.search(r"\b(contact info|phone number|reach you)\b", user_input, re.I):
        return random.choice(contact_responses)

    elif re.search(r"\b(thank you|thanks|thx)\b", user_input, re.I):
        return random.choice(thanks_responses)

    elif re.search(r"\b(bye|goodbye|see you|exit)\b", user_input, re.I):
        return random.choice(bye_responses)

    else:
        return random.choice(fallback_responses)