import boto3
 
def lambda_handler(event, context):
    s3 = boto3.client('s3')
    source_bucket = ''
    dest_bucket   = ''
    file_key      = ''
 
    # Copy ICC report file from source to destination bucket
    s3.copy_object(
        CopySource={'Bucket': source_bucket, 'Key': file_key},
        Bucket=dest_bucket,
        Key=file_key
    )
    return {
        'statusCode': 200,
        'body': f'Copied {file_key} to {dest_bucket}'
    }
