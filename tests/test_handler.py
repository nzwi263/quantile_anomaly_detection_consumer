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


def test_handler_init_producer():
    assert {'body': '{"message": "Anomaly insights generated successfully!"}', 'statusCode': 200} == lambda_handler(
        {
            "body": json.dumps(
                {
                    "date": "23-11-2022"
                }
            )
        },
        []
    )
