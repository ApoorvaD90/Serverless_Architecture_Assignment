import boto3

# Initialize EC2 client
ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    # Describe all instances
    response = ec2.describe_instances()

    auto_stop_instances = []
    auto_start_instances = []

    # Loop through reservations and instances
    for reservation in response['Reservations']:
        for instance in reservation['Instances']:

            instance_id = instance['InstanceId']

            # Get tags safely
            tags = instance.get('Tags', [])

            for tag in tags:

                # Check Action tag
                if tag['Key'] == 'Action':

                    if tag['Value'] == 'Auto-Stop':
                        auto_stop_instances.append(instance_id)

                    elif tag['Value'] == 'Auto-Start':
                        auto_start_instances.append(instance_id)

    # Stop instances
    if auto_stop_instances:
        ec2.stop_instances(InstanceIds=auto_stop_instances)

        print(f"Stopped Instances: {auto_stop_instances}")

    # Start instances
    if auto_start_instances:
        ec2.start_instances(InstanceIds=auto_start_instances)

        print(f"Started Instances: {auto_start_instances}")

    return {
        'statusCode': 200,
        'body': 'EC2 start/stop actions completed successfully'
    }