# ==========================================
# MY FIRST CLAUDE PROJECT - NO DATABASE NEEDED!
# ==========================================

# Step 1: Import the libraries we need
import anthropic
import pandas as pd

# Step 2: YOUR CLAUDE API KEY - Put it here!
CLAUDE_API_KEY = "sk-ant-api03-YOUR_KEY_HERE"

# Step 3: Create some sample data (no database needed!)
print("📊 STEP 1: Creating sample data...")

data = {
    'Employee': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Department': ['Sales', 'IT', 'HR', 'IT', 'Sales'],
    'Salary': [50000, 75000, 62000, 88000, 54000],
    'Age': [25, 32, 28, 35, 29],
    'Years_Experience': [3, 8, 5, 12, 4]
}

df = pd.DataFrame(data)

print("✅ Data created!")
print(df)
print("\n" + "="*50)

# Step 4: Connect to Claude
print("🤖 STEP 2: Connecting to Claude...")

client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

# Step 5: Ask Claude a question about our data
print("💬 STEP 3: Asking Claude questions...")

# Question 1: Basic analysis
question_1 = f"""
Analyze this employee data and answer these questions:
1. What is the average salary?
2. Which department has the highest average salary?
3. Who is the highest paid employee?

Data:
{df.to_string()}

Please give clear, simple answers.
"""

print("⏳ Waiting for Claude...")
response_1 = client.messages.create(
    model="claude-3-haiku-20240307",
    max_tokens=500,
    messages=[{"role": "user", "content": question_1}]
)

print("\n💡 CLAUDE'S ANSWERS:")
print("="*50)
print(response_1.content[0].text)
print("="*50)

# Question 2: Recommendation
question_2 = f"""
Based on this data, answer:
1. Who should get a promotion and why?
2. Is there any pattern you notice?

Data:
{df.to_string()}
"""

response_2 = client.messages.create(
    model="claude-3-haiku-20240307",
    max_tokens=500,
    messages=[{"role": "user", "content": question_2}]
)

print("\n💡 MORE INSIGHTS:")
print("="*50)
print(response_2.content[0].text)
print("="*50)

print("\n✅ PROJECT COMPLETE! 🎉")
