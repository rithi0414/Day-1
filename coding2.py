def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    # Feature 1: Attendance Support
    elif "attendance" in question:
        return "Check your attendance percentage with your class advisor."

    # Feature 2: Library Support
    elif "library" in question:
        return "Visit the college library to check book availability and library timings."

    else:
        return "Sorry, I need more information."

print("AI STUDENT ASSISTANT")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)