# This code uses LangChain's `RecursiveCharacterTextSplitter.from_language` configured for Markdown to split a sample README string 
# into structure-aware chunks (respecting headings, lists, and code blocks) of up to 200 characters with no overlap. 
# It then prints the total number of resulting chunks (`len(chunks)`) and displays the content of the first chunk (`chunks[0]`).

#from langchain.text_splitter import RecursiveCharacterTextSplitter,Language
from langchain_text_splitters import RecursiveCharacterTextSplitter,Language

text = """
# Project Name: Smart Student Tracker

A simple Python-based project to manage and track student data, including their grades, age, and academic status.


## Features

- Add new students with relevant info
- View student details
- Check if a student is passing
- Easily extendable class-based design


## 🛠 Tech Stack

- Python 3.10+
- No external dependencies


## Getting Started

1. Clone the repo  
   ```bash
   git clone https://github.com/your-username/student-tracker.git

"""

# Initialize the splitter
splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.MARKDOWN,
    chunk_size=200,
    chunk_overlap=0,
)

# Perform the split
chunks = splitter.split_text(text)

print(len(chunks))
print(chunks[0])