# ==========================================
# CHAT WITH YOUR DATA - INTERACTIVE!
# ==========================================

# Step 1: Import libraries
import anthropic
import pandas as pd

# Step 2: YOUR CLAUDE API KEY - Put it here!
CLAUDE_API_KEY = "sk-ant-api03-YOUR_KEY_HERE"

# Step 3: Create the SAME sample data as p.py
data = {
    'Employee': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
    'Department': ['Sales', 'IT', 'HR', 'IT', 'Sales'],
    'Salary': [50000, 75000, 62000, 88000, 54000],
    'Age': [25, 32, 28, 35, 29],
    'Years_Experience': [3, 8, 5, 12, 4]
}

df = pd.DataFrame(data)

# Step 4: Connect to Claude
client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

# Step 5: Show welcome message
print("\n" + "="*50)
print("🎯 DATA CHAT - Ask me anything!")
print("="*50)
print(f"📊 I have data on {len(df)} employees")
print("="*50)
print("\nExample questions:")
print("  - Who earns the most?")
print("  - What's the average salary?")
print("  - Show me everyone in IT")
print("  - Who should be promoted?")
print("\nType 'exit' to quit\n")

# Step 6: Keep asking questions until user exits
while True:
    
    # Get question from user
    question = input("❓ Your question: ")
    
    # Check if user wants to exit
    if question.lower() == 'exit':
        print("\n👋 Goodbye!")
        break
    
    # Skip if empty question
    if question.strip() == "":
        print("⚠️ Please type a question!\n")
        continue
    
    # Step 7: Prepare prompt for Claude
    prompt = f"""
    You are a helpful data analyst. Answer this question using ONLY the data below.
    
    DATA:
    {df.to_string()}
    
    QUESTION: {question}
    
    Give a clear, friendly answer with specific numbers from the data.
    """
    
    # Step 8: Send to Claude
    print("🤔 Thinking...")
    
    try:
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=500,
            messages=[{"role": "user", "content": prompt}]
        )
        
        # Step 9: Show answer
        print("\n💡 ANSWER:")
        print(response.content[0].text)
        print("\n" + "-"*50 + "\n")
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Check your API key and internet connection\n")
