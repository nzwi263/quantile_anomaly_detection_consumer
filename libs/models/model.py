######################################
#
# Title: model.py
# Purpose: Main model for the project
# Author: Nzwisisa Chidembo
# Date Created: 24 Dec 2022
# Date Updated: 24 Dec 2022
#
#######################################
from libs.helpers.constants_helper import *
from libs.helpers.mongodb_helper import mongodb_aggregate, mongodb_bulk_write

from pymongo import UpdateOne
from bson.objectid import ObjectId
import logging
import json

from datetime import datetime, timedelta

# from aws_xray_sdk.core import xray_recorder
import pandas as pd

logger = logging.getLogger()
logger.setLevel(LOG_LEVEL)


class Model:

    def __init__(self, request):
        self.request = json.loads(request)

    # @xray_recorder.capture('model_get_target_date')
    def get_target_date(self, date):
        date_time_str = f'{date} 03:00:00'
        target_date_obj = datetime.strptime(
            date_time_str, '%d-%m-%Y %H:%M:%S')
        target_date = target_date_obj.strftime("%Y-%m-%d")

        return target_date

    # @xray_recorder.capture('model_get_dates')
    def get_dates(self, date, signal_type):
        signal_days = int(signal_type[:-4])

        date_time_str = f'{date} 03:00:00'
        start_date_obj = datetime.strptime(
            date_time_str, '%d-%m-%Y %H:%M:%S')
        end_date_obj = start_date_obj + timedelta(days=1)
        start_date_obj = start_date_obj - timedelta(days=signal_days)

        start_date = start_date_obj.strftime("%Y-%m-%d")
        end_date = end_date_obj.strftime("%Y-%m-%d")

        return start_date, end_date

    # @xray_recorder.capture('model_generate_anomaly_insights')
    def generate_anomaly_insights(self):
        signal_types = ['3-Day', '7-Day', '30-Day']
        message = ''

        try:
            for payload in self.request:
                for signal_type in signal_types:
                    start_date, end_date = self.get_dates(payload['date'], signal_type)

                    assets_risk_scores = mongodb_aggregate(
                        signal_type=signal_type,
                        start_date=start_date,
                        end_date=end_date
                    )['documents']

                    logger.info(f'Number of documents: {len(assets_risk_scores)}')

                    signal_type_payload = []

                    for asset_risk_score in assets_risk_scores:
                        df = pd.DataFrame(
                            [
                                asset_risk_score['latest_prices_datetime'],
                                asset_risk_score['latest_prices_data'],
                                asset_risk_score['market_cap_scores_data'],
                                asset_risk_score['liquidity_risk_scores_data'],
                                asset_risk_score['volatility_risk_scores_data'],
                                asset_risk_score['latest_volumes_data'],
                                asset_risk_score['latest_market_caps_data'],
                                asset_risk_score['volatility_indexes_data']
                            ],
                        index=[
                            'timestamp',
                            'latest_price_has_anomaly',
                            'market_cap_score_has_anomaly',
                            'liquidity_risk_score_has_anomaly',
                            'volatility_risk_score_has_anomaly',
                            'latest_volume_has_anomaly',
                            'latest_market_cap_has_anomaly',
                            'volatility_index_has_anomaly'
                        ]).T

                        ts = df['timestamp']
                        data = df.loc[:, "latest_price_has_anomaly": "volatility_index_has_anomaly"]

                        for column in data.columns:
                            param = column

                            qv1 = data[param].quantile(0.25)
                            # qv2 = data[param].quantile(0.5)
                            qv3 = data[param].quantile(0.75)
                            qv_limit = QUANTILE_DEVIATION_LIMIT * (qv3 - qv1)

                            un_outliers_mask = (data[param] > qv3 + qv_limit) | (data[param] < qv1 - qv_limit)
                            # un_outliers_data = data[param][un_outliers_mask]
                            un_outliers_name = ts[un_outliers_mask]

                            outliers_list = [x[:10] for x in un_outliers_name.tolist()]

                            if self.get_target_date(payload['date']) in outliers_list:
                                logger.debug(f'Anomaly found in asset (id.value): {asset_risk_score["id"]["value"]}')
                                logger.debug(f'Anomaly found in asset (_id): {asset_risk_score["_id"]}')
                                logger.debug(f'Anomaly found in asset (symbol): {asset_risk_score["symbol"]}')
                                logger.debug(f'Anomaly found for {param}!')
                                logger.debug(f'Anomaly date: {self.get_target_date(payload["date"])}')
                                logger.debug(f'Anomaly outliers: {outliers_list}')
                                logger.debug('************************************************')

                                signal_type_payload.append(
                                    UpdateOne(
                                        {
                                            '_id': ObjectId(asset_risk_score['id']['value']),
                                        },
                                        {
                                            '$set': {
                                                param: True
                                            }
                                        }
                                    )
                                )

                    logger.info(f'No. of {signal_type} anomalies detected is {len(signal_type_payload)}')
                    logger.debug(signal_type_payload)

                    mongodb_bulk_write(signal_type_payload)

                    # break
            
            message = 'Anomaly insights generated successfully!'

        except Exception as e:
            logger.exception('Anomaly insights generation failed!')
            message = str(e)

        return message
