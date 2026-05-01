import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Todos')

def lambda_handler(event, context):
    """
    POST /todos - Create a new todo
    """
    try:
        # Parse request body
        body = json.loads(event.get('body', '{}'))
        title = body.get('title')
        
        if not title:
            return {
                'statusCode': 400,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*',
                    'Access-Control-Allow-Methods': 'POST, OPTIONS',
                    'Access-Control-Allow-Headers': 'Content-Type'
                },
                'body': json.dumps({'error': 'Title is required'})
            }
        
        # Generate new ID
        response = table.scan()
        existing_ids = [int(item['id']) for item in response.get('Items', [])]
        new_id = max(existing_ids, default=0) + 1
        
        # Insert new todo
        table.put_item(Item={
            'id': new_id,
            'title': title,
            'done': False
        })
        
        result = {
            'success': True,
            'message': 'Todo added!',
            'id': new_id,
            'title': title,
            'done': False
        }
        
        return {
            'statusCode': 201,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            'body': json.dumps(result)
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            'body': json.dumps({'error': str(e)})
        }