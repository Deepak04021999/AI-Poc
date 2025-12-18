1 Create Virtual Environment
python -m venv venv

2 Activate:

Windows
.\venv\Scripts\Activate.ps1

3 Install Dependencies

pip install -r requirements.txt

4 Groq API Configuration

4.1 Generate API Key

4.1.1 Sign up at https://console.groq.com/home

Create an API key

4.1.2 Set Environment Variable

PowerShell

setx GROQ_API_KEY "your_api_key_here"

Run Streamlit from the same terminal session.

5 Running the Application

Start the Streamlit app:

5.1 streamlit run app.py


The application will open at:

http://localhost:8501

6 Using the Application
6.1 Submit POS Issue

Enter POS error description

Optionally upload a screenshot

7 Automated Processing

I have used PaddleOCR to extract the text from the screenshot as it is opensource but if i had access to azure document intelligence then it would be easy to extract and also its one of the best in the industry

GPT-OSS categorizes issue and severity

Known issues return resolution steps

Unknown issues create a ticket

8.Ticket Handling

Tickets are stored locally in:

tickets.json
As in future we can replace this with FreshService API and assign tickets to the developer team

Each ticket includes:

Summary,Severity,Description,Timestamp,Status

9.Deployment Options
9.1 Demo Deployment

Run Streamlit locally or we can deploy this application in streamlit cloud as well

10 Instructions to Testing the Solution

Check the Known_issues.json and try any question we will be getting answer from the resolution steps only and if we ask some random questions then it would create a new ticket which would get append to tickets.json