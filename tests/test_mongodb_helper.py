######################################
#
# Title: test_mongodb_helper.py
# Purpose: Test set for mongodb_helper.py
# Author: Nzwisisa Chidembo
# Date Created: 24 Dec 2022
# Date Updated: 24 Dec 2022
#
#######################################
import pytest
import json
from bson.objectid import ObjectId

from libs.helpers.mongodb_helper import mongodb_aggregate, mongodb_bulk_write
from pymongo import UpdateOne

def test_mongodb_helper_mongodb_aggregate():
    assert 2677 == len(mongodb_aggregate(
        signal_type="3-Day",
        start_date="2022-11-20",
        end_date="2022-11-24"
    )['documents'])

def test_mongodb_helper_mongodb_bulk_write():
    assert 1 == mongodb_bulk_write(
        [
            UpdateOne(
                {
                    '_id': ObjectId('6392333f153cc9c20467c88f')
                },
                {
                    '$set': {
                        'latest_price_has_anomaly': True
                    }
                }
            )
        ]
    )['nMatched']
