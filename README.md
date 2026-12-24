# AQA A-level Physics (7408) textbook

A PDF textbook in the layout of the Edexcel maths books. Each chapter is one Python script that builds one PDF. **Read `AGENTS.md` before writing anything**, whether you are a person or an AI.

## Setup
1. Install Python, Node and Google Chrome.
2. `npm install` (fonts) and `pip install playwright pypdf`. Two more fonts must be installed on the computer itself: Fira Sans and Liberation Serif (both free). Without them the PDF still builds, but the text looks wrong and the pages break in different places.
3. Run `papers/download.bat` on Windows. It fetches the past papers, mark schemes and data sheet from the web into its own folder. They are AQA's copyright, so `.gitignore` keeps them out of the repo. Keep the repo private.
4. `python chapters/ch2/build.py` rebuilds Chapter 2. If Chrome isn't found, set the `CHROME` environment variable to its path.

## Build the rest of the book
Open Claude Code in this folder and type `/build-book`. It follows `BUILD_BOOK.md`, checks each chapter with a separate agent, and saves progress in `TODO.md`. When a session ends or usage runs out, open it again and type `/build-book` to carry on.
