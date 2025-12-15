import asyncio
import sys
import os
import uuid
import json
from datetime import datetime
from httpx import AsyncClient, ASGITransport
from pymongo import MongoClient

# Add the project root to the python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import the FastAPI app and settings
try:
    from app.main import app
    from app.core.config import settings
except ImportError as e:
    print(f"Error importing app: {e}")
    print("Make sure you are running this script from the 'backend' directory.")
    sys.exit(1)

# MongoDB Connection for Verification
try:
    mongo_client = MongoClient(settings.MONGODB_URI)
    # Extract database name from URI or use default if not present
    # Simple parsing, assuming standard URI format or default 'penny_db'
    db_name = settings.MONGODB_URI.split('/')[-1].split('?')[0] or 'penny_db'
    db = mongo_client[db_name]
    collection = db['purchase_orders_cleaned']
    print(f"Connected to MongoDB: {db_name}.{collection.name}")
except Exception as e:
    print(f"Error connecting to MongoDB for verification: {e}")
    sys.exit(1)

def get_ground_truth(question_id):
    """Execute the ground truth query for a specific question."""
    try:
        if question_id == 1:
            # "How many purchase orders were created in January 2014?"
            start_date = datetime(2014, 1, 1)
            end_date = datetime(2014, 2, 1)
            count = collection.count_documents({
                "Creation Date": {"$gte": start_date, "$lt": end_date}
            })
            return f"{count} orders"

        elif question_id == 2:
            # "Which quarter in 2014 had the highest total spending?"
            pipeline = [
                {"$match": {"Creation Date": {"$gte": datetime(2014, 1, 1), "$lt": datetime(2015, 1, 1)}}},
                {"$group": {
                    "_id": {"$ceil": {"$divide": [{"$month": "$Creation Date"}, 3]}},
                    "total_spending": {"$sum": "$Total Price"}
                }},
                {"$sort": {"total_spending": -1}},
                {"$limit": 1}
            ]
            result = list(collection.aggregate(pipeline))
            if result:
                quarter = int(result[0]['_id'])
                amount = result[0]['total_spending']
                return f"Quarter {quarter} with ${amount:,.2f}"
            return "No data found"

        elif question_id == 3:
            # "What are the top 5 most frequent Acquisition Methods?"
            pipeline = [
                {"$group": {"_id": "$Acquisition Method", "count": {"$sum": 1}}},
                {"$sort": {"count": -1}},
                {"$limit": 5}
            ]
            results = list(collection.aggregate(pipeline))
            return ", ".join([f"{r['_id']} ({r['count']})" for r in results])

        elif question_id == 4:
            # "Who are the top 10 suppliers by total transaction amount?"
            pipeline = [
                {"$group": {"_id": "$Supplier Name", "total_amount": {"$sum": "$Total Price"}}},
                {"$sort": {"total_amount": -1}},
                {"$limit": 10}
            ]
            results = list(collection.aggregate(pipeline))
            return "\n".join([f"{i+1}. {r['_id']}: ${r['total_amount']:,.2f}" for i, r in enumerate(results)])
        
        elif question_id == 5:
             # "What is the average Total Price of a purchase order?"
             pipeline = [{"$group": {"_id": None, "avg_price": {"$avg": "$Total Price"}}}]
             result = list(collection.aggregate(pipeline))
             if result:
                 return f"${result[0]['avg_price']:,.2f}"
             return "No data"

        elif question_id == 6:
            # "Which Department spent the most money in 2014?"
            pipeline = [
                {"$match": {"Creation Date": {"$gte": datetime(2014, 1, 1), "$lt": datetime(2015, 1, 1)}}},
                {"$group": {"_id": "$Department Name", "total": {"$sum": "$Total Price"}}},
                {"$sort": {"total": -1}},
                {"$limit": 1}
            ]
            result = list(collection.aggregate(pipeline))
            if result:
                return f"{result[0]['_id']} (${result[0]['total']:,.2f})"
            return "No data"
            
    except Exception as e:
        return f"Error calculating ground truth: {e}"

# Test examples with complexity
TEST_CASES = [
    {"id": 1, "complexity": "Easy", "question": "How many purchase orders were created in January 2014?"},
    {"id": 5, "complexity": "Easy", "question": "What is the average Total Price of a purchase order?"},
    {"id": 3, "complexity": "Medium", "question": "What are the top 5 most frequent Acquisition Methods?"},
    {"id": 6, "complexity": "Medium", "question": "Which Department spent the most money in 2014?"},
    {"id": 2, "complexity": "Complex", "question": "Which quarter in 2014 had the highest total spending?"},
    {"id": 4, "complexity": "Complex", "question": "Who are the top 10 suppliers by total transaction amount?"}
]

async def run_evaluation():
    print("Starting Chatbot Evaluation...")
    print("Generating report to 'evaluation_report.md'...")
    print("-" * 50)

    output_file = "evaluation_report.md"
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# Chatbot Evaluation Report\n\n")
        f.write(f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")

        # Create a single client for all requests
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            
            for test_case in TEST_CASES:
                i = test_case["id"]
                question = test_case["question"]
                complexity = test_case["complexity"]
                
                print(f"Processing Test Case {i} ({complexity})...")
                
                # Get Ground Truth
                ground_truth = get_ground_truth(i)
                
                # Get Chatbot Answer
                chatbot_response = ""
                
                thread_id = str(uuid.uuid4())
                payload = {
                    "message": question,
                    "thread_id": thread_id,
                    "user_email": "eval_script@example.com"
                }
                
                try:
                    async with client.stream("POST", "/chatbot/chat/stream", json=payload) as response:
                        if response.status_code != 200:
                            error_msg = f"Error: Status code {response.status_code}"
                            print(error_msg)
                            chatbot_response = error_msg
                        else:
                            async for line in response.aiter_lines():
                                if line.startswith("data: "):
                                    try:
                                        data = json.loads(line[6:])
                                        if data["type"] == "ai_message":
                                            chatbot_response = data["content"]
                                    except json.JSONDecodeError:
                                        pass
                    
                    # Write to file
                    f.write(f"## Test Case {i}: {complexity}\n")
                    f.write(f"**Question:** {question}\n\n")
                    f.write(f"**Chatbot Answer:**\n> {chatbot_response}\n\n")
                    f.write(f"**Ground Truth:**\n> {ground_truth}\n\n")
                    f.write("---\n\n")
                    
                except Exception as e:
                    print(f"An error occurred for case {i}: {e}")
                    f.write(f"## Test Case {i}: {complexity}\n")
                    f.write(f"**Question:** {question}\n\n")
                    f.write(f"**Error:** {e}\n\n")
                    f.write("---\n\n")

    print("-" * 50)
    print(f"Evaluation complete. Report saved to {output_file}")

if __name__ == "__main__":
    # Windows specific event loop policy fix
    if sys.platform == 'win32':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        
    asyncio.run(run_evaluation())
