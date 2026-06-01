import boto3
from datetime import datetime, timedelta

cloudwatch = boto3.client('cloudwatch', region_name='us-east-1')
sns = boto3.client('sns')

TOPIC_ARN = 'arn:aws:sns:us-east-1:024757002386:BillingAlertsTopic'
THRESHOLD = 0.5

def lambda_handler(event, context):

    end_time = datetime.utcnow()
    start_time = end_time - timedelta(days=1)

    response = cloudwatch.get_metric_statistics(
        Namespace='AWS/Billing',
        MetricName='EstimatedCharges',
        Dimensions=[
            {
                'Name': 'Currency',
                'Value': 'USD'
            }
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=86400,
        Statistics=['Maximum']
    )

    datapoints = response['Datapoints']

    if not datapoints:
        print("No billing data found")
        return

    latest_charge = max(
        datapoints,
        key=lambda x: x['Timestamp']
    )['Maximum']

    print(f"Current AWS Bill: ${latest_charge}")

    if latest_charge > THRESHOLD:

        message = (
            f"AWS Billing Alert!\n\n"
            f"Current Charges: ${latest_charge}\n"
            f"Threshold: ${THRESHOLD}"
        )

        sns.publish(
            TopicArn=TOPIC_ARN,
            Subject='AWS Billing Alert',
            Message=message
        )

        print("SNS alert sent")

    else:
        print("Billing below threshold")
