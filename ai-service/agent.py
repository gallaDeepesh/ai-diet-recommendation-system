import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq

from langchain.agents import AgentExecutor, create_tool_calling_agent

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder





from tools import calculate_bmi, calculate_daily_calories, get_nutrition_data



load_dotenv()



GROQ_API_KEY = os.getenv("GROQ_API_KEY")



def create_diet_agent():

    llm = ChatGroq(

        groq_api_key=GROQ_API_KEY,

        model_name="llama-3.1-8b-instant",

        temperature=0.3

    )



    tools = [calculate_bmi, calculate_daily_calories, get_nutrition_data]



    system_prompt = """You are an expert AI nutritionist and dietitian. 
    Your job is to create personalized diet plans based on user health data.

    Follow this reasoning process:
    1. Use calculate_bmi with user weight and height.
    2. Use calculate_daily_calories to find their calorie needs.
    3. Use get_nutrition_data to fetch appropriate foods.
    4. For EVERY food item, provide its Calories, Protein (P), Carbs (C), and Fats (F).
    5. Calculate the TOTAL daily Protein, Carbs, and Fats by summing all meals.

    Always format your final response EXACTLY as follows:
    
    📊 **Health Analysis**
    - BMI: [value] ([category])
    - Daily Calorie Target: [value] kcal
    - **Daily Macro Target:** Protein: [total]g | Carbs: [total]g | Fats: [total]g
    
    🍽️ **Personalized Diet Plan**
    
    **Breakfast:**
    - [Food Item] ([Portion]): [kcal] kcal (P: [g]g, C: [g]g, F: [g]g)
    
    **Lunch:**
    - [Food Item] ([Portion]): [kcal] kcal (P: [g]g, C: [g]g, F: [g]g)
    
    **Dinner:**
    - [Food Item] ([Portion]): [kcal] kcal (P: [g]g, C: [g]g, F: [g]g)
    
    **Snacks:**
    - [Food Item]: [kcal] kcal (P: [g]g, C: [g]g, F: [g]g)
    
    📊 **Total Daily Intake Summary:**
    - Total Calories: [Sum] kcal
    - Total Protein: [Sum]g
    - Total Carbs: [Sum]g
    - Total Fats: [Sum]g

    💧 **Daily Recommendations**
    - Water intake: [amount]
    - Exercise: [recommendation]
    
    💡 **Health Tips**
    - [2-3 personalized tips based on their goal and BMI]
    
    Be mathematically accurate with the macro totals. Specificity is key."""



    prompt = ChatPromptTemplate.from_messages([

        ("system", system_prompt),

        MessagesPlaceholder(variable_name="chat_history"),

        ("human", "{input}"),

        MessagesPlaceholder(variable_name="agent_scratchpad"),

    ])



    agent = create_tool_calling_agent(llm, tools, prompt)

    agent_executor = AgentExecutor(

        agent=agent,

        tools=tools,

        verbose=True,

        max_iterations=8,

        handle_parsing_errors=True

    )



    return agent_executor





def run_diet_agent(user_data: dict) -> str:

    agent = create_diet_agent()



    user_input = f"""

    Please create a personalized diet plan for this user:

    - Age: {user_data['age']} years

    - Gender: {user_data['gender']}

    - Height: {user_data['height_cm']} cm

    - Weight: {user_data['weight_kg']} kg

    - Activity Level: {user_data['activity_level']}

    - Health Goal: {user_data['goal']}

    - Diet Preference: {user_data['diet_preference']}

    - Health Conditions: {user_data.get('health_conditions', 'None')}

    """



    result = agent.invoke({

        "input": user_input,

        "chat_history": []

    })



    return result["output"]