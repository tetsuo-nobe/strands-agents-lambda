from strands_tools import retrieve, current_time
from strands import Agent
from strands.models import BedrockModel

import os
import json

import boto3
from botocore.exceptions import ClientError

s3 = boto3.client('s3')
BUCKET_NAME = os.environ.get("AGENT_BUCKET")

system_prompt = """あなたは優秀なアシスタントです。
ユーザーからの問い合わせに丁寧に回答して下さい。
"""

def get_agent_object(key: str):
    
    try:
        response = s3.get_object(Bucket=BUCKET_NAME, Key=key)
        content = response['Body'].read().decode('utf-8')
        state = json.loads(content)
        
        return Agent(
            messages=state["messages"],
            system_prompt=state["system_prompt"]
        )
    
    except ClientError as e:
        if e.response['Error']['Code'] == 'NoSuchKey':
            return None
        else:
            raise  # 別のエラーの場合は再度 raise する
            
def put_agent_object(key: str, agent: Agent):
    
    state = {
        "messages": agent.messages,
        "system_prompt": agent.system_prompt
    }
    
    content = json.dumps(state)
    
    response = s3.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=content.encode('utf-8'),
        ContentType='application/json'
    )
    
    return response

def create_agent():
    model = BedrockModel(
        model_id="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
        additional_request_fields={
            "thinking": {
                "type":"disabled",
            }
        },
    )

    return Agent(
        model=model,
        system_prompt=system_prompt
    )


def lambda_handler(event,context):

    """情報を取得するエンドポイント。"""
    prompt = event.get('prompt')
    session_id = event.get('session_id')

    try:
        agent = get_agent_object(key=f"sessions/{session_id}.json")
        
        if not agent:
            agent = create_agent()
        
        response = agent(prompt)
        
        content = str(response)
        
        put_agent_object(key=f"sessions/{session_id}.json", agent=agent)
        
        return content
    except Exception as e:
        raise e