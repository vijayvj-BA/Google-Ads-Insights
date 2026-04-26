from google_ads_api import GoogleAdsAPI
import pandas as pd

def main():
    api = GoogleAdsAPI()

    # Get campaigns
    campaigns_df = api.get_campaigns()
    print("Campaigns:")
    print(campaigns_df)
    campaigns_df.to_csv('campaigns.csv', index=False)

    # # Get campaign performance
    # performance_df = api.get_campaign_performance()
    # print("\nCampaign Performance:")
    # print(performance_df.head())
    # performance_df.to_csv('campaign_performance.csv', index=False)

    # # Generate insights
    # if not performance_df.empty:
    #     # Aggregate by campaign
    #     agg_df = performance_df.groupby(['customer_id', 'campaign_id', 'campaign_name']).agg({
    #         'impressions': 'sum',
    #         'clicks': 'sum',
    #         'cost': 'sum',
    #         'conversions': 'sum',
    #         'conversions_value': 'sum'
    #     }).reset_index()

    #     # Calculate metrics
    #     agg_df['ctr'] = agg_df['clicks'] / agg_df['impressions'] * 100  # Click-through rate
    #     agg_df['cpc'] = agg_df['cost'] / agg_df['clicks']  # Cost per click
    #     agg_df['cpa'] = agg_df['cost'] / agg_df['conversions'] if agg_df['conversions'].sum() > 0 else 0  # Cost per acquisition
    #     agg_df['roas'] = agg_df['conversions_value'] / agg_df['cost'] if agg_df['cost'].sum() > 0 else 0  # Return on ad spend

    #     print("\nAggregated Campaign Insights:")
    #     print(agg_df)

    #     # Top performing campaigns by conversions
    #     top_campaigns = agg_df.sort_values('conversions', ascending=False).head(5)
    #     print("\nTop 5 Campaigns by Conversions:")
    #     print(top_campaigns[['customer_id', 'campaign_name', 'conversions', 'cost', 'roas']])

    #     agg_df.to_csv('campaign_insights.csv', index=False)

    # # Get ad groups for a specific campaign (if any)
    # if not campaigns_df.empty:
    #     first_campaign_id = campaigns_df.iloc[0]['id']
    #     ad_groups_df = api.get_ad_groups(campaign_id=first_campaign_id)
    #     print(f"\nAd Groups for Campaign {first_campaign_id}:")
    #     print(ad_groups_df)
    #     ad_groups_df.to_csv('ad_groups.csv', index=False)

    # Get ad performance
    ad_performance_df = api.get_ad_performance()
    print("\nAd Performance (first 10 rows):")
    print(ad_performance_df.head(10))
    ad_performance_df.to_csv('ad_performance.csv', index=False)

if __name__ == "__main__":
    main()