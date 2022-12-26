#######################################
#
# Title: mongodb_helper.py
# Purpose: MongoDB Data API helper
# Author: Nzwisisa Chidembo
# Date Created: 01 Nov 2022
# Date Updated: 01 Nov 2022
#
#######################################
from libs.helpers.constants_helper import *

import pymongo
import requests
import json
import logging

logger = logging.getLogger()
logger.setLevel(LOG_LEVEL)

# from aws_xray_sdk.core import xray_recorder


# @xray_recorder.capture('mongodb_helper_mongodb_aggregate')
def mongodb_aggregate(signal_type, start_date, end_date):
    signal_days = int(signal_type[:-4]) + 1

    message = None

    print('Data received in mongodb_find')
    print(f'start_date / end_date: {start_date} / {end_date}')

    try:
        url = MONGODB_RSKYCLUSTER_PLAYGROUND_URL + 'action/aggregate'

        print('Beginning of payload formatting')

        payload = json.dumps({
            "dataSource": MONGODB_RSKYCLUSTER_DATA_SOURCE,
            "database": MONGODB_RSKYCLUSTER_DATABASE,
            "collection": MONGODB_RSKYCLUSTER_COINGECKO_ONCHAIN_SCORES_COLLECTION,
            "pipeline": [
                {
                    '$match': {
                        'timestamp': {
                            '$gte': start_date, 
                            '$lt': end_date
                        }, 
                        'signal_type': {
                            '$eq': signal_type
                        }
                    }
                }, {
                    '$project': {
                        'id': 1, 
                        'symbol': 1, 
                        'name': 1, 
                        'ids': {
                            'timestamp': '$timestamp', 
                            'value': '$_id'
                        }, 
                        'latest_prices': {
                            'timestamp': '$timestamp', 
                            'value': '$latest_price'
                        }, 
                        'market_cap_scores': {
                            'timestamp': '$timestamp', 
                            'value': '$market_cap_score_numeric'
                        }, 
                        'liquidity_risk_scores': {
                            'timestamp': '$timestamp', 
                            'value': '$liquidity_risk_score_numeric'
                        }, 
                        'volatility_risk_scores': {
                            'timestamp': '$timestamp', 
                            'value': '$volatility_risk_score_numeric'
                        }, 
                        'latest_volumes': {
                            'timestamp': '$timestamp', 
                            'value': '$latest_volume'
                        }, 
                        'latest_market_caps': {
                            'timestamp': '$timestamp', 
                            'value': '$latest_market_cap'
                        }, 
                        'volatility_indexes': {
                            'timestamp': '$timestamp', 
                            'value': '$volatility_index'
                        }
                    }
                }, {
                    '$group': {
                        '_id': '$id', 
                        'symbol': {
                            '$first': '$symbol'
                        }, 
                        'name': {
                            '$first': '$name'
                        }, 
                        'ids': {
                            '$addToSet': '$ids'
                        }, 
                        'latest_prices': {
                            '$addToSet': '$latest_prices'
                        }, 
                        'market_cap_scores': {
                            '$addToSet': '$market_cap_scores'
                        }, 
                        'liquidity_risk_scores': {
                            '$addToSet': '$liquidity_risk_scores'
                        }, 
                        'volatility_risk_scores': {
                            '$addToSet': '$volatility_risk_scores'
                        }, 
                        'latest_volumes': {
                            '$addToSet': '$latest_volumes'
                        }, 
                        'latest_market_caps': {
                            '$addToSet': '$latest_market_caps'
                        }, 
                        'volatility_indexes': {
                            '$addToSet': '$volatility_indexes'
                        }
                    }
                }, {
                    '$project': {
                        'symbol': 1, 
                        'name': 1, 
                        'ids': {
                            '$sortArray': {
                                'input': '$ids', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }, 
                        'latest_prices': {
                            '$sortArray': {
                                'input': '$latest_prices', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }, 
                        'market_cap_scores': {
                            '$sortArray': {
                                'input': '$market_cap_scores', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }, 
                        'liquidity_risk_scores': {
                            '$sortArray': {
                                'input': '$liquidity_risk_scores', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }, 
                        'volatility_risk_scores': {
                            '$sortArray': {
                                'input': '$volatility_risk_scores', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }, 
                        'latest_volumes': {
                            '$sortArray': {
                                'input': '$latest_volumes', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }, 
                        'latest_market_caps': {
                            '$sortArray': {
                                'input': '$latest_market_caps', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }, 
                        'volatility_indexes': {
                            '$sortArray': {
                                'input': '$volatility_indexes', 
                                'sortBy': {
                                    'timestamp': 1
                                }
                            }
                        }
                    }
                }, {
                    '$match': {
                        'latest_prices': {
                            '$size': signal_days
                        }, 
                        'market_cap_scores': {
                            '$size': signal_days
                        }, 
                        'liquidity_risk_scores': {
                            '$size': signal_days
                        }, 
                        'volatility_risk_scores': {
                            '$size': signal_days
                        }, 
                        'latest_volumes': {
                            '$size': signal_days
                        }, 
                        'latest_market_caps': {
                            '$size': signal_days
                        }, 
                        'volatility_indexes': {
                            '$size': signal_days
                        }, 
                        'ids': {
                            '$size': signal_days
                        }
                    }
                }, {
                    '$project': {
                        'symbol': 1, 
                        'name': 1, 
                        'id': {
                            '$arrayElemAt': [
                                '$ids', -1
                            ]
                        }, 
                        'latest_prices_data': '$latest_prices.value', 
                        'latest_prices_datetime': '$latest_prices.timestamp', 
                        'market_cap_scores_data': '$market_cap_scores.value', 
                        'market_cap_scores_datetime': '$market_cap_scores.timestamp', 
                        'liquidity_risk_scores_data': '$liquidity_risk_scores.value', 
                        'liquidity_risk_scores_datetime': '$liquidity_risk_scores.timestamp', 
                        'volatility_risk_scores_data': '$volatility_risk_scores.value', 
                        'volatility_risk_scores_datetime': '$volatility_risk_scores.timestamp', 
                        'latest_volumes_data': '$latest_volumes.value', 
                        'latest_volumes_datetime': '$latest_volumes.timestamp', 
                        'latest_market_caps_data': '$latest_market_caps.value', 
                        'latest_market_caps_datetime': '$latest_market_caps.timestamp', 
                        'volatility_indexes_data': '$volatility_indexes.value', 
                        'volatility_indexes_datetime': '$volatility_indexes.timestamp'
                    }
                }
            ]
        })

        print('End of payload formatting')

        headers = {
            'Content-Type': 'application/json',
            'api-key': MONGODB_RSKYCLUSTER_DATA_API_KEY
        }

        resp = requests.request("POST", url, headers=headers, data=payload)
        message = resp.text
    except Exception as e:
        logging.exception('Failed to get mongodb aggregate result')
        message = [
            {
                'message': str(e)
            }
        ]

    return json.loads(message)


# @xray_recorder.capture('mongodb_helper_mongodb_bulk_write')
def mongodb_bulk_write(data):
    message = None
    try:
        logger.info('Start of mongodb_bulk_write')

        client = pymongo.MongoClient(f'mongodb+srv://{MONGODB_RSKYCLUSTER_DATABASE_USER_NAME}:{MONGODB_RSKYCLUSTER_DATABASE_USER_PASSWORD}@rskycluster0.k2fss.mongodb.net/?retryWrites=true&w=majority')
        db = client[MONGODB_RSKYCLUSTER_DATABASE]
        collection = db[MONGODB_RSKYCLUSTER_COINGECKO_ONCHAIN_SCORES_COLLECTION]
        result = collection.bulk_write(data)
        logger.debug(result.bulk_api_result)
        message = result.bulk_api_result

        logger.info('End of mongodb_bulk_write')
    except Exception as e:
        logging.exception('Failed to get mongodb bulk write result')
        message = [
            {
                'message': str(e)
            }
        ]

    return message
