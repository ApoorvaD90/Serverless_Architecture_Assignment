import boto3
from datetime import datetime

# Initialize EC2 client
ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    # Get instance ID from CloudWatch/EventBridge event
    instance_id = event['detail']['instance-id']

    # Current date
    current_date = datetime.now().strftime('%Y-%m-%d')

    # Add tags
    ec2.create_tags(
        Resources=[instance_id],
        Tags=[
            {
                'Key': 'LaunchDate',
                'Value': current_date
            },
            {
                'Key': 'Environment',
                'Value': 'Development'
            }
        ]
    )

    print(f"Tags added to instance: {instance_id}")

    return {
        'statusCode': 200,
        'body': f'Tagging completed for {instance_id}'
    }