import json
import boto3
import os

s3 = boto3.client('s3')
BUCKET_NAME = os.environ.get('BUCKET_NAME', 'resume-portfolio-jade-2026')

def lambda_handler(event, context):
    http_method = event.get('httpMethod', '')
    path = event.get('path', '')

    # Upload resume file
    if http_method == 'POST' and path == '/upload':
        return upload_resume(event)
    
    # Get resume info
    elif http_method == 'GET' and path == '/resume':
        return get_resume(event)
    
    else:
        return response(200, {'message': 'Resume Portfolio API is running!'})

def upload_resume(event):
    try:
        body = json.loads(event.get('body', '{}'))
        file_name = body.get('file_name')
        file_content = body.get('file_content')

        if not file_name or not file_content:
            return response(400, {'error': 'file_name and file_content are required'})

        s3.put_object(
            Bucket=BUCKET_NAME,
            Key=f'resumes/{file_name}',
            Body=file_content
        )

        return response(200, {'message': f'{file_name} uploaded successfully!'})
    except Exception as e:
        return response(500, {'error': str(e)})

def get_resume(event):
    try:
        objects = s3.list_objects_v2(Bucket=BUCKET_NAME, Prefix='resumes/')
        files = [obj['Key'] for obj in objects.get('Contents', [])]
        return response(200, {'files': files})
    except Exception as e:
        return response(500, {'error': str(e)})

def response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(body)
    }
