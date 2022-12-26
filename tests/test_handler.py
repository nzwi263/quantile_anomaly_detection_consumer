######################################
#
# Title: test_handler.py
# Purpose: Test set for handler.py
# Author: Nzwisisa Chidembo
# Date Created: 26 Dec 2022
# Date Updated: 26 Dec 2022
#
#######################################

import pytest
import json

from handler import lambda_handler


def test_handler_lambda_handler():
    assert 'Anomaly insights generated successfully!' == lambda_handler(
        {
           "Records": [
               {
                   "messageId": "059f36b4-87a3-44ab-83d2-661975830a7d",
                   "receiptHandle": "AQEBwJnKyrHigUMZj6rYigCgxlaS3SLy0a...",
                   "body": json.dumps(
                       [
                           {
                               "date": "23-11-2022"
                           }
                       ]
                   ),
                   "attributes": {
                       "ApproximateReceiveCount": "1",
                       "SentTimestamp": "1545082649183",
                       "SenderId": "AIDAIENQZJOLO23YVJ4VO",
                       "ApproximateFirstReceiveTimestamp": "1545082649185"
                   },
                   "messageAttributes": {},
                   "md5OfBody": "e4e68fb7bd0e697a0ae8f1bb342846b3",
                   "eventSource": "aws:sqs",
                   "eventSourceARN": "arn:aws:sqs:eu-west-1:123456789012:my-queue",
                   "awsRegion": "eu-west-1"
               }
           ]
        }, []
    )