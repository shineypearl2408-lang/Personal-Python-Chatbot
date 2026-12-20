import streamlit as st

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Personal Python Chatbot",
    page_icon="🐍",
    layout="wide"
)

# PYTHON KNOWLEDGE BASE
knowledge_base = {
    "python": {
        "answer": "Python is a high-level, interpreted programming language known for its simple syntax.",
        "example": "print('Hello, World!')"
    },

    "variable": {
        "answer": "A variable is a name used to store data in Python.",
        "example": "name = 'Shiney'\nage = 20\nprint(name)"
    },

    "data types": {
        "answer": "Python data types include int, float, string, boolean, list, tuple and dictionary.",
        "example": "age = 20\nprice = 99.5\nname = 'Python'\nprint(type(age))"
    },

    "list": {
        "answer": "A list is an ordered and changeable collection of elements.",
        "example": "numbers = [10, 20, 30]\nnumbers.append(40)\nprint(numbers)"
    },

    "tuple": {
        "answer": "A tuple is an ordered collection that cannot be changed after creation.",
        "example": "colors = ('red', 'blue', 'green')\nprint(colors)"
    },

    "dictionary": {
        "answer": "A dictionary stores data in key-value pairs.",
        "example": "student = {'name': 'Ravi', 'age': 20}\nprint(student['name'])"
    },

    "set": {
        "answer": "A set is an unordered collection of unique elements.",
        "example": "numbers = {1, 2, 2, 3}\nprint(numbers)"
    },

    "loop": {
        "answer": "A loop is used to execute a block of code repeatedly.",
        "example": "for i in range(5):\n    print(i)"
    },

    "for": {
        "answer": "A for loop is used to iterate over a sequence of elements.",
        "example": "for i in range(1, 6):\n    print(i)"
    },

    "while": {
        "answer": "A while loop repeats code as long as a condition is true.",
        "example": "count = 1\nwhile count <= 5:\n    print(count)\n    count += 1"
    },

    "function": {
        "answer": "A function is a reusable block of code that performs a specific task.",
        "example": "def greet():\n    print('Hello!')\n\ngreet()"
    },

    "lambda": {
        "answer": "A lambda function is a small anonymous function written in a single expression.",
        "example": "square = lambda x: x * x\nprint(square(5))"
    },

    "oops": {
        "answer": "Object-Oriented Programming is a programming approach based on classes and objects.",
        "example": "class Student:\n    name = 'Ravi'\n\ns = Student()\nprint(s.name)"
    },

    "class": {
        "answer": "A class is a blueprint used to create objects.",
        "example": "class Car:\n    color = 'Red'\n\ncar1 = Car()\nprint(car1.color)"
    },

    "inheritance": {
        "answer": "Inheritance allows one class to use the properties and methods of another class.",
        "example": "class Animal:\n    def sound(self):\n        print('Animal sound')\n\nclass Dog(Animal):\n    pass\n\nd = Dog()\nd.sound()"
    },

    "exception": {
        "answer": "Exception handling is used to manage errors using try and except blocks.",
        "example": "try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')"
    },

    "file": {
        "answer": "File handling allows us to create, read and write files using Python.",
        "example": "with open('notes.txt', 'w') as file:\n    file.write('Hello Python')"
    },

    "module": {
        "answer": "A module is a Python file containing reusable functions, classes and variables.",
        "example": "import math\nprint(math.sqrt(25))"
    },

    "string": {
        "answer": "A string is a sequence of characters enclosed in quotation marks.",
        "example": "message = 'Hello Python'\nprint(message)"
    },

    "casting": {
        "answer": "Type casting means converting one data type into another.",
        "example": "number = '100'\nnumber = int(number)\nprint(number)"
    }
}


# AVAILABLE TOPICS
topics = {
    "Python Basics": ["python", "variable", "string", "casting"],
    "Data Structures": ["data types", "list", "tuple", "dictionary", "set"],
    "Loops": ["loop", "for", "while"],
    "Functions": ["function", "lambda"],
    "Object-Oriented Programming": ["oops", "class", "inheritance"],
    "Other Python Concepts": ["exception", "file", "module"]
}


# FIND ANSWERS
def get_answer(question):

    question = question.lower().strip()

    # Exact keyword match
    if question in knowledge_base:
        return knowledge_base[question]

    # Match complete keywords first
    for key, value in knowledge_base.items():
        if key in question.split():
            return value

    # Match multi-word keywords
    for key, value in knowledge_base.items():
        if " " in key and key in question:
            return value

    # Match keywords in longer questions
    for key, value in knowledge_base.items():
        if key in question:
            return value

    return None


# CUSTOM CSS
def load_css():
    try:
        with open("style.css", "r", encoding="utf-8") as file:
            st.markdown(
                f"<style>{file.read()}</style>",
                unsafe_allow_html=True
            )
    except FileNotFoundError:
        st.warning("style.css file not found.")


load_css()


# SESSION STATE
if "messages" not in st.session_state:
    st.session_state.messages = []

if "question_count" not in st.session_state:
    st.session_state.question_count = 0


# SIDEBAR
with st.sidebar:

    st.markdown("## 🐍 Python Bot")

    st.markdown("---")

    st.markdown("### 📚 Learning Topics")

    for topic, keywords in topics.items():

        with st.expander(topic):

            for keyword in keywords:

                if st.button(
                    keyword.title(),
                    key=f"topic_{keyword}",
                    use_container_width=True
                ):

                    st.session_state.messages.append({
                        "role": "user",
                        "content": keyword
                    })

                    st.session_state.question_count += 1

                    result = get_answer(keyword)

                    if result:
                        response = result["answer"]
                        example = result["example"]
                    else:
                        response = "Sorry, I don't know that answer yet."
                        example = ""

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response,
                        "example": example
                    })

                    st.rerun()

    st.markdown("---")

    st.markdown("### 📊 Chat Statistics")

    st.metric(
        "Questions Asked",
        st.session_state.question_count
    )

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.question_count = 0
        st.rerun()


# MAIN WEBSITE
st.markdown(
    """
    <div class="hero">
        <div class="hero-icon">🐍</div>
        <h1>Personal Python Chatbot</h1>
        <p>Your personal assistant for learning Python programming.</p>
        <span class="badge">PYTHON LEARNING ASSISTANT</span>
    </div>
    """,
    unsafe_allow_html=True
)


# WELCOME SECTION
st.markdown(
    """
    <div class="welcome-box">
        <h3>👋 Welcome to Python Learning!</h3>
        <p>
        Ask me anything about Python programming.
        I can explain concepts and provide simple code examples
        to help you understand better.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# QUICK TOPIC BUTTONS
st.markdown("### 💡 Explore Python Concepts")

col1, col2, col3, col4 = st.columns(4)

quick_topics = [
    ("🐍 Python Basics", "python"),
    ("📦 Data Structures", "list"),
    ("🔁 Loops", "loop"),
    ("⚙️ Functions", "function")
]

for column, (label, keyword) in zip(
    [col1, col2, col3, col4],
    quick_topics
):

    with column:

        if st.button(label, use_container_width=True):

            result = get_answer(keyword)

            st.session_state.messages.append({
                "role": "user",
                "content": keyword
            })

            st.session_state.question_count += 1

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "example": result["example"]
            })

            st.rerun()


st.markdown("---")

st.markdown("### 💬 Chat with Python Bot")


# DISPLAY CHAT HISTORY
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if message["role"] == "assistant":

            if message.get("example"):

                st.markdown("**💻 Python Example:**")

                st.markdown(
                    message["example"]
                )

                


# CHAT INPUT
question = st.chat_input(
    "Ask a Python question..."
)


# PROCESS USER QUESTION
if question:

    question = question.strip()

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        st.session_state.question_count += 1

        if question.lower() in ["hi", "hello", "hey"]:

            response = {
                "answer": "Hello! Welcome to your Personal Python Chatbot. What would you like to learn today?",
                "example": ""
            }

        elif question.lower() == "help":

            response = {
                "answer": "You can ask me about Python basics, variables, data types, lists, tuples, dictionaries, loops, functions, classes, inheritance, exceptions and file handling.",
                "example": ""
            }

        else:

            response = get_answer(question)

            if response is None:

                response = {
                    "answer": "Sorry, I don't know that answer yet. Please try another Python keyword or select a topic from the sidebar.",
                    "example": ""
                }

        st.session_state.messages.append({
            "role": "assistant",
            "content": response["answer"],
            "example": response["example"]
        })

        st.rerun()


# FOOTER
st.markdown(
    """
    <div class="footer">
        <p>🐍 Personal Python Chatbot</p>
        <p>Designed to make Python learning simple and interactive.</p>
        <p>Made with Python, Streamlit, HTML and CSS.</p>
    </div>
    """,
    unsafe_allow_html=True
)