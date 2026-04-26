# Google Ads API Data Extraction and Insights

This project extracts data from Google Ads API using Python and generates insights about campaign performance.

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Configure your credentials in `config.py`:
   - Obtain a developer token from Google Ads.
   - Create OAuth 2.0 credentials (client ID and secret).
   - Get a refresh token.
   - Set your customer ID.

## Usage

Run the main script to extract data and generate insights:

```
python main.py
```

This will:
- Fetch campaigns
- Retrieve campaign performance metrics
- Calculate key metrics like CTR, CPC, CPA, ROAS
- Identify top-performing campaigns
- Export data to CSV files

## Files

- `config.py`: API credentials
- `google_ads_api.py`: API methods for data extraction
- `main.py`: Main script to run data extraction and insights
- `requirements.txt`: Python dependencies

## Next Steps

- Create visualizations using matplotlib or seaborn
- Implement optimization scenarios based on insights