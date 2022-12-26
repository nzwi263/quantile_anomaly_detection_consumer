######################################
#
# Title: handler.py
# Purpose: Entry file to function
# Author: Nzwisisa Chidembo
# Date Created: 26 Dec 2022
# Date Updated: 26 Dec 2022
#
#######################################
from libs.helpers.constants_helper import *
from libs.models.model import Model

import json
import logging

# from aws_xray_sdk.core import xray_recorder

logger = logging.getLogger()
logger.setLevel(LOG_LEVEL)


# @xray_recorder.capture('handler_lambda_handler')
def lambda_handler(event, context):
    message = ''

    try:
        logger.info('event received!')
        logger.info(event)

        for record in event['Records']:
            message = Model(record['body']).generate_anomaly_insights()
    except Exception as e:
        logger.exception('Message processing failed!')
        message = str(e)
        raise Exception(e)

    return message
