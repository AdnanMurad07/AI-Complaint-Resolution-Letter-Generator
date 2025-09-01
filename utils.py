import google.generativeai as genai

genai.configure(api_key="AIzaSyAZ8Ov7mF1HCp57e3plsrxpWYo1ANUYpWI")
model = genai.GenerativeModel("gemini-2.5-flash")

def generate_resolution_letter(customer_name, company_name, complaint, resolution):
    prompt = f"""
    Write a formal business complaint resolution letter.

    Customer Name: {customer_name}
    Company Name: {company_name}
    Complaint: {complaint}
    Resolution: {resolution}

    The letter must be polite, professional, and structured like:

    Dear {customer_name},

    [Acknowledgement of the issue]
    [Apology and understanding]
    [Resolution details]
    [Closing with appreciation]

    Sincerely,  
    {company_name}
    """

    output = model.generate_content(prompt)
    return output.text
