######################################
#
# Title: test_model.py
# Purpose: Test set for model.py
# Author: Nzwisisa Chidembo
# Date Created: 23 Sept 2021
# Date Updated: 23 Sept 2021
#
#######################################
import pytest
import json

from libs.models.model import Model

def test_model_get_dates():
    assert ('2022-11-20', '2022-11-24') == Model(
        json.dumps(
            {
                "date": "23-11-2022"
            }
        )
    ).get_dates(signal_type="3-Day")

def test_model_generate_anomaly_insights():
    assert 3 == Model(
        json.dumps(
            {
                "date": "23-11-2022"
            }
        )
    ).generate_anomaly_insights()