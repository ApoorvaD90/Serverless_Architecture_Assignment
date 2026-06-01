import json
import boto3

sns = boto3.client('sns')

TOPIC_ARN = 'arn:aws:sns:us-east-1:024757002386:DynamoDBAlertsTopic'

def lambda_handler(event, context):

    for record in event['Records']:

        if record['eventName'] == 'MODIFY':

            old_image = record['dynamodb'].get('OldImage', {})
            new_image = record['dynamodb'].get('NewImage', {})

            message = (
                f"DynamoDB Item Updated\n\n"
                f"Old Item:\n{json.dumps(old_image, indent=2)}\n\n"
                f"New Item:\n{json.dumps(new_image, indent=2)}"
            )

            sns.publish(
                TopicArn=TOPIC_ARN,
                Subject='DynamoDB Item Updated',
                Message=message
            )

            print("SNS Notification Sent")

    return {
        'statusCode': 200
    }
