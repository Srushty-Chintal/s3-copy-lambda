import boto3
import os

s3 = boto3.client("s3")

def lambda_handler(event, context):
    source_bucket = event["detail"]["bucket"]["name"]
    file_key = event["detail"]["object"]["key"]
    destination_bucket = os.environ["DEST_BUCKET"]

    s3.copy_object(
        CopySource={"Bucket": source_bucket, "Key": file_key},
        Bucket=destination_bucket,
        Key=file_key
    )

    return {
        "statusCode": 200,
        "body": "File copied successfully"
    }