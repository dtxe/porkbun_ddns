import os.path
import yaml
import logging

# Import provider modules
from providers import porkbun, cloudflare

logging.basicConfig(level=logging.INFO)


def main():
    # Load config
    config_path = os.path.join(os.path.dirname(__file__), 'config.yml')
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)

    if 'entries' not in config:
        logging.error('No entries found in config.yml')
        return

    # Process each entry
    for entry in config['entries']:
        provider = entry.get('provider')
        domain = entry.get('domain')
        
        if not provider or not domain:
            logging.warning(f'Skipping entry with missing provider or domain: {entry}')
            continue

        logging.info(f'Processing {domain} with provider {provider}')

        # Route to the correct provider module
        if provider == 'porkbun':
            api_key = entry.get('api_key')
            api_secret = entry.get('api_secret')
            
            if not api_key or not api_secret:
                logging.error(f'Missing API credentials for {domain}')
                continue
            
            res = porkbun.update(api_key, api_secret, domain)
            
            if res is None:
                pass  # No update needed
            elif res.get('status') != 'SUCCESS':
                logging.error(f'Failed to update {domain}: {res}')
            else:
                logging.info(f'Successfully updated {domain}: {res}')
        
        elif provider == 'cloudflare':
            api_token = entry.get('api_token')
            zone_id = entry.get('zone_id')
            
            if not api_token or not zone_id:
                logging.error(f'Missing API token or zone_id for {domain}')
                continue
            
            res = cloudflare.update(api_token, zone_id, domain)
            
            if res is None:
                pass  # No update needed
            elif not res.get('success'):
                logging.error(f'Failed to update {domain}: {res}')
            else:
                logging.info(f'Successfully updated {domain}: {res}')
        
        else:
            logging.warning(f'Unknown provider "{provider}" for domain {domain}')


if __name__ == '__main__':
    main()
