import os
import sys
import boto3

file_name = sys.argv[1]

s3_client = boto3.client('s3')

