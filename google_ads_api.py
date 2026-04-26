import pandas as pd
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException
from config import DEVELOPER_TOKEN, CLIENT_ID, CLIENT_SECRET, REFRESH_TOKEN, CUSTOMER_ID

class GoogleAdsAPI:
    def __init__(self):
        self.client = self._initialize_client()
        self.customer_id = CUSTOMER_ID.replace('-', '')
        self.accessible_customer_ids = self._get_accessible_customer_ids()
        if len(self.accessible_customer_ids) > 1:
            self.is_manager = True
            self.client_customer_ids = [cid for cid in self.accessible_customer_ids if cid != self.customer_id]
        else:
            self.is_manager = False
            self.client_customer_ids = self.accessible_customer_ids

    def _is_manager_account(self):
        """Check if the account is a manager account."""
        # Not used anymore, but kept for reference
        return self.is_manager

    def _get_accessible_customer_ids(self):
        """Get list of accessible customer IDs."""
        try:
            customer_service = self.client.get_service("CustomerService")
            accessible_customers = customer_service.list_accessible_customers()
            # Extract IDs from resource_names
            ids = []
            for resource_name in accessible_customers.resource_names:
                cid = resource_name.split('/')[-1]
                ids.append(cid)
            return ids
        except GoogleAdsException as ex:
            print(f"Failed to get accessible accounts: {ex.error.message}")
            return [self.customer_id]

    def _initialize_client(self):
        credentials = {
            "developer_token": DEVELOPER_TOKEN,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "refresh_token": REFRESH_TOKEN,
            "use_proto_plus": True,
        }
        return GoogleAdsClient.load_from_dict(credentials)

    def get_campaigns(self):
        """Retrieve list of campaigns."""
        campaigns = []
        for cid in self.client_customer_ids:
            try:
                ga_service = self.client.get_service("GoogleAdsService")
                query = """
                    SELECT
                        campaign.id,
                        campaign.name,
                        campaign.status
                    FROM campaign
                    ORDER BY campaign.id
                """
                response = ga_service.search(customer_id=cid, query=query)
                for row in response:
                    campaign = row.campaign
                    campaigns.append({
                        'customer_id': cid,
                        'id': campaign.id,
                        'name': campaign.name,
                        'status': campaign.status.name
                    })
            except GoogleAdsException as ex:
                print(f"Request failed for customer {cid} with status {ex.error.code().name}: {ex.error.message}")
        return pd.DataFrame(campaigns)

    def get_campaign_performance(self, date_range='LAST_30_DAYS'):
        """Retrieve campaign performance metrics."""
        performance = []
        for cid in self.client_customer_ids:
            try:
                ga_service = self.client.get_service("GoogleAdsService")
                query = f"""
                    SELECT
                        campaign.id,
                        campaign.name,
                        metrics.impressions,
                        metrics.clicks,
                        metrics.cost_micros,
                        metrics.conversions,
                        metrics.conversions_value,
                        segments.date
                    FROM campaign
                    WHERE segments.date DURING {date_range}
                    ORDER BY segments.date, campaign.id
                """
                response = ga_service.search(customer_id=cid, query=query)
                for row in response:
                    metrics = row.metrics
                    campaign = row.campaign
                    segments = row.segments
                    performance.append({
                        'customer_id': cid,
                        'campaign_id': campaign.id,
                        'campaign_name': campaign.name,
                        'date': segments.date,
                        'impressions': metrics.impressions,
                        'clicks': metrics.clicks,
                        'cost': metrics.cost_micros / 1_000_000,  # Convert micros to currency
                        'conversions': metrics.conversions,
                        'conversions_value': metrics.conversions_value
                    })
            except GoogleAdsException as ex:
                print(f"Request failed for customer {cid} with status {ex.error.code().name}: {ex.error.message}")
        return pd.DataFrame(performance)

    def get_ad_groups(self, campaign_id=None):
        """Retrieve list of ad groups, optionally filtered by campaign."""
        ad_groups = []
        for cid in self.client_customer_ids:
            try:
                ga_service = self.client.get_service("GoogleAdsService")
                where_clause = f"WHERE campaign.id = {campaign_id}" if campaign_id else ""
                query = f"""
                    SELECT
                        ad_group.id,
                        ad_group.name,
                        ad_group.status,
                        campaign.id,
                        campaign.name
                    FROM ad_group
                    {where_clause}
                    ORDER BY ad_group.id
                """
                response = ga_service.search(customer_id=cid, query=query)
                for row in response:
                    ad_group = row.ad_group
                    campaign = row.campaign
                    ad_groups.append({
                        'customer_id': cid,
                        'id': ad_group.id,
                        'name': ad_group.name,
                        'status': ad_group.status.name,
                        'campaign_id': campaign.id,
                        'campaign_name': campaign.name
                    })
            except GoogleAdsException as ex:
                print(f"Request failed for customer {cid} with status {ex.error.code().name}: {ex.error.message}")
        return pd.DataFrame(ad_groups)

    def get_ad_performance(self, date_range='LAST_30_DAYS', campaign_id=None):
        """Retrieve ad performance metrics."""
        performance = []
        for cid in self.client_customer_ids:
            try:
                ga_service = self.client.get_service("GoogleAdsService")
                where_parts = []
                if campaign_id:
                    where_parts.append(f"campaign.id = {campaign_id}")
                where_parts.append(f"segments.date DURING {date_range}")
                where_clause = "WHERE " + " AND ".join(where_parts)
                query = f"""
                    SELECT
                        ad_group_ad.ad.id,
                        ad_group_ad.ad.name,
                        ad_group_ad.ad.final_urls,
                        ad_group.id,
                        ad_group.name,
                        campaign.id,
                        campaign.name,
                        metrics.impressions,
                        metrics.clicks,
                        metrics.cost_micros,
                        metrics.conversions,
                        segments.date
                    FROM ad_group_ad
                    {where_clause}
                    ORDER BY segments.date, ad_group_ad.ad.id
                """
                response = ga_service.search(customer_id=cid, query=query)
                for row in response:
                    ad = row.ad_group_ad.ad
                    ad_group = row.ad_group
                    campaign = row.campaign
                    metrics = row.metrics
                    segments = row.segments
                    performance.append({
                        'customer_id': cid,
                        'ad_id': ad.id,
                        'ad_name': ad.name,
                        'final_urls': ad.final_urls,
                        'ad_group_id': ad_group.id,
                        'ad_group_name': ad_group.name,
                        'campaign_id': campaign.id,
                        'campaign_name': campaign.name,
                        'date': segments.date,
                        'impressions': metrics.impressions,
                        'clicks': metrics.clicks,
                        'cost': metrics.cost_micros / 1_000_000,
                        'conversions': metrics.conversions
                    })
            except Exception as ex:
                print(f"Request failed for customer {cid}: {str(ex)}")
        return pd.DataFrame(performance)