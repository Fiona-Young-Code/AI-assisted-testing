import openai

openai.api_key = "your_api_key"

def generate_test_cases(api_desc):
    prompt = f"""
You are a QA engineer. Based on the following API description, generate test cases.

API:
{api_desc}

Include:
1. Positive test cases
2. Negative test cases
3. Edge cases
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message["content"]


if __name__ == "__main__":
    api = """
POST /login
params:
- email
- password
"""

    result = generate_test_cases(api)
    print(result)
