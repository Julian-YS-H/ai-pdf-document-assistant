📘 AI PDF Knowledge Assistant

An AI-powered assistant that answers user questions strictly based on provided PDF documents.

If the information is not found in the documents, the system will explicitly state that no data is available, preventing hallucinated answers.

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

✨ Key Features

•	📄 Load and analyze multiple PDF documents

•	💬 Interactive Q\&A via command line

•	🧠 Answers are generated only from document content

•	🚫 Will not fabricate answers if information is missing

•	🔒 No API keys stored in code or repository

•	🪟 Optimized for Windows environment

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

🧩 System Requirements

•	Windows 10 / 11

•	Python 3.10 or later

•	Internet connection (for AI API access)

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

📦 Installation

1\.	Clone or download this repository

2\.	Open PowerShell in the project directory

3\.	Install required Python packages:

pip install -r requirements.txt

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

🔑 API Key Setup (Required)

This system requires an OpenAI API key.

Windows (PowerShell)

setx OPENAI\_API\_KEY "your-api-key-here"

⚠️ After setting the key, close and reopen PowerShell for it to take effect.

Important

•	The developer does not provide API keys

•	API usage and billing are the responsibility of the user

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

📁 PDF Document Setup

1\.	Place all PDF files into the designated PDF folder

2\.	The system will automatically load all PDFs in the folder at startup

3\.	To add new documents, simply add new PDFs and restart the program

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

▶️ How to Run

Option 1: Double-click (Recommended for non-technical users)

start\_ai.bat

Option 2: PowerShell

python doc\_ai\_pdf\_folder\_memory-v1.py

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

🧪 Usage Example

📁 PDF 文件載入完成（含多文件）



你：釜山入住飯店是？

AI：釜山入住的飯店是釜山索拉利亞西鐵飯店。



你：那一間飯店住幾晚？

AI：文件中未提供相關資訊，因此無法回答。

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

🔁 Updating PDF Content

If new PDF files are added:

1\.	Copy the new PDF files into the PDF folder

2\.	Restart the program

3\.	No reconfiguration or re-training is required

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

🛡️ Security \& Data Policy

•	No API keys are hard-coded

•	No confidential data is uploaded to the repository

•	All document processing is performed locally

•	Only document-derived content is used for responses

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

🧑‍💼 Support \& Maintenance

•	This project includes up to 3 months of post-delivery support

•	Support covers:

o	Bug fixes

o	Usage clarification

•	Feature requests or enhancements may require a separate agreement

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

📜 License \& Usage

•	This project is delivered for internal or agreed usage only

•	Redistribution or resale requires explicit permission

•	Ownership and usage scope depend on the delivery agreement

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

📬 Contact

For support, customization, or commercial inquiries,

please contact the developer directly.







