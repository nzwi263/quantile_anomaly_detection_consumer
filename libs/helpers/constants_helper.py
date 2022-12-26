######################################
#
# Title: constants_helper.py
# Purpose: Project wide constants
# Author: Nzwisisa Chidembo
# Date Created: 23 Sept 2021
# Date Updated: 23 Sept 2021
#
#######################################
import logging
import os

# Logging
LOG_LEVEL = logging.INFO

# mongodb_helper.py
MONGODB_RSKYCLUSTER_REGION = os.getenv(
    'MONGODB_RSKYCLUSTER_REGION', 'not_provided')
MONGODB_RSKYCLUSTER_DATA_API_APP_ID = os.getenv(
    'MONGODB_RSKYCLUSTER_DATA_API_APP_ID', 'not_provided')
MONGODB_RSKYCLUSTER_DATA_API_KEY = os.getenv(
    'MONGODB_RSKYCLUSTER_DATA_API_KEY', 'not_provided')
MONGODB_RSKYCLUSTER_PLAYGROUND_URL = f'https://{MONGODB_RSKYCLUSTER_REGION}.aws.data.mongodb-api.com/app/{MONGODB_RSKYCLUSTER_DATA_API_APP_ID}/endpoint/data/v1/'
MONGODB_RSKYCLUSTER_DATA_SOURCE = os.getenv(
    'MONGODB_RSKYCLUSTER_DATA_SOURCE', 'not_provided')
MONGODB_RSKYCLUSTER_DATABASE = os.getenv(
    'MONGODB_RSKYCLUSTER_DATABASE', 'not_provided')
MONGODB_RSKYCLUSTER_COINGECKO_ONCHAIN_SCORES_COLLECTION = os.getenv(
    'MONGODB_RSKYCLUSTER_COINGECKO_ONCHAIN_SCORES_COLLECTION', 'not_provided')

MONGODB_RSKYCLUSTER_DATABASE_USER_NAME = os.getenv(
    'MONGODB_RSKYCLUSTER_DATABASE_USER_NAME', 'not_provided')
MONGODB_RSKYCLUSTER_DATABASE_USER_PASSWORD = os.getenv(
    'MONGODB_RSKYCLUSTER_DATABASE_USER_PASSWORD', 'not_provided')

# model.py
QUANTILE_DEVIATION_LIMIT = int(os.getenv(
    'QUANTILE_DEVIATION_LIMIT', 'not_provided'))