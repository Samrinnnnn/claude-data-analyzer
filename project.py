"""
Claude Data Analyzer - Simple AI-Powered Data Analysis
This project uses Claude API to analyze employee data
"""

import anthropic
import pandas as pd

# Your Claude API Key
CLAUDE_API_KEY = "YOUR_KEY_HERE"  # Replace with your key

def analyze_data():
    """Main function to analyze data with Claude"""
    
    # Create sample data
    data = {
        'Employee': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
        'Department': ['Sales', 'IT', 'HR', 'IT', 'Sales'],
        'Salary': [50000, 75000, 62000, 88000, 54000],
        'Age': [25, 32, 28, 35, 29],
        'Experience': [3, 8, 5, 12, 4]
    }
    
    df = pd.DataFrame(data)
    print("📊 Data loaded:", len(df), "employees")
    
    # Connect to Claude
    client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)
    
    # Ask for analysis
    prompt = f"""
    Analyze this data and tell me:
    1. Average salary
    2. Best department
    3. Any interesting patterns
    
    Data: {df.to_string()}
    """
    
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    
    print("\n💡 ANALYSIS:\n")
    print(response.content[0].text)

if __name__ == "__main__":
    analyze_data()

--next
