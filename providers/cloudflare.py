import requests
import logging
from typing import Optional, Dict, Any

logging.basicConfig(level=logging.INFO)


class Cloudflare:
    """Cloudflare DNS API client for updating A records."""

    def __init__(self, api_token: str, zone_id: str):
        self.api_token = api_token
        self.zone_id = zone_id
        self.api_url = 'https://api.cloudflare.com/client/v4'
        self.headers = {
            'Authorization': f'Bearer {api_token}',
            'Content-Type': 'application/json'
        }

    def get_my_ip(self) -> str:
        """Get current public IP address."""
        # Use Cloudflare's trace endpoint
        response = requests.get('https://1.1.1.1/cdn-cgi/trace')
        response.raise_for_status()
        
        for line in response.text.split('\n'):
            if line.startswith('ip='):
                return line.split('=')[1]
        
        raise Exception('Could not determine public IP address')

    def get_dns_record(self, name: str) -> Optional[Dict[str, Any]]:
        """Get DNS A record by name."""
        url = f'{self.api_url}/zones/{self.zone_id}/dns_records'
        params = {
            'type': 'A',
            'name': name
        }
        
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        
        data = response.json()
        if data['success'] and data['result']:
            return data['result'][0]
        
        return None

    def create_dns_record(self, name: str, content: str) -> Dict[str, Any]:
        """Create a new DNS A record."""
        url = f'{self.api_url}/zones/{self.zone_id}/dns_records'
        payload = {
            'type': 'A',
            'name': name,
            'content': content,
            'ttl': 60,  # 60 seconds (or 1 for auto)
            'proxied': False
        }
        
        response = requests.post(url, headers=self.headers, json=payload)
        response.raise_for_status()
        
        return response.json()

    def update_dns_record(self, record_id: str, name: str, content: str) -> Dict[str, Any]:
        """Update an existing DNS A record."""
        url = f'{self.api_url}/zones/{self.zone_id}/dns_records/{record_id}'
        payload = {
            'type': 'A',
            'name': name,
            'content': content,
            'ttl': 60,
            'proxied': False
        }
        
        response = requests.patch(url, headers=self.headers, json=payload)
        response.raise_for_status()
        
        return response.json()

    def update_dns(self, name: str, new_ip: str) -> Optional[Dict[str, Any]]:
        """Update DNS record to point to new IP address."""
        current_record = self.get_dns_record(name)
        
        if current_record is None:
            # Create new record
            logging.info(f'Creating new record at {name} with {new_ip}.')
            return self.create_dns_record(name, new_ip)
        elif current_record['content'] != new_ip:
            # Update existing record
            logging.info(f'Updating {name} from {current_record["content"]} => {new_ip}.')
            return self.update_dns_record(current_record['id'], name, new_ip)
        else:
            # No change needed
            logging.info(f'{name} already matches specified IP ({new_ip}). No changes made.')
            return None


def update(api_token: str, zone_id: str, domain: str) -> Optional[Dict[str, Any]]:
    """Update DNS record for a domain using Cloudflare API."""
    cf = Cloudflare(api_token, zone_id)
    current_ip = cf.get_my_ip()
    res = cf.update_dns(domain, current_ip)
    return res
